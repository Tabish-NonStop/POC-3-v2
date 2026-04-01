from typing import Any, Dict, Optional

from sqlalchemy.orm import Session

from app.models.pipeline import Pipeline
from app.models.pipeline_run import PipelineRun
from app.models.pipeline_run_artifact import PipelineRunArtifact
from app.models.pipeline_run_event import PipelineRunEvent
from app.models.pipeline_run_process_stat import PipelineRunProcessStat
from app.models.pipeline_task import PipelineTask
from app.services.artifact_service import discover_artifacts


def compute_progress_percent(stats: dict) -> float:
    total = stats.get("totalCount") or 0
    if total <= 0:
        return 0.0

    done = (
        (stats.get("succeededCount") or 0)
        + (stats.get("failedCount") or 0)
        + (stats.get("cachedCount") or 0)
    )
    return round((done / total) * 100, 2)


def derive_run_status(payload: dict) -> str:
    event_type = payload.get("event")
    metadata = payload.get("metadata") or {}
    workflow = metadata.get("workflow") or {}
    success = workflow.get("success")

    if event_type == "completed":
        if success is True:
            return "COMPLETED"
        if success is False:
            return "FAILED"

    if event_type in {"started"}:
        return "STARTING"

    if event_type in {"process_submitted", "process_started", "process_completed"}:
        return "RUNNING"

    return "UNKNOWN"


def get_or_create_pipeline(payload: dict, db: Session) -> Optional[Pipeline]:
    metadata = payload.get("metadata") or {}
    workflow = metadata.get("workflow") or {}

    script_path = workflow.get("scriptFile")
    script_name = workflow.get("scriptName")
    project_dir = workflow.get("projectDir")
    run_name = payload.get("runName")

    if not script_path:
        return None

    pipeline = db.query(Pipeline).filter(Pipeline.script_path == script_path).first()
    if pipeline:
        if script_name and not pipeline.script_name:
            pipeline.script_name = script_name
        if project_dir and not pipeline.project_dir:
            pipeline.project_dir = project_dir
        if run_name and not pipeline.name:
            pipeline.name = run_name
        return pipeline

    pipeline = Pipeline(
        name=script_name or run_name or "Unnamed Pipeline",
        script_name=script_name,
        script_path=script_path,
        project_dir=project_dir,
    )
    db.add(pipeline)
    db.flush()
    return pipeline


def upsert_pipeline_run(payload: dict, db: Session, pipeline: Optional[Pipeline]) -> Optional[PipelineRun]:
    run_id = payload.get("runId")
    if not run_id:
        return None

    metadata = payload.get("metadata") or {}
    workflow = metadata.get("workflow") or {}
    parameters = metadata.get("parameters") or {}
    stats = workflow.get("stats") or {}

    pipeline_run = db.query(PipelineRun).filter(PipelineRun.run_id == run_id).first()

    if not pipeline_run:
        pipeline_run = PipelineRun(
            pipeline_id=pipeline.id if pipeline else None,
            run_id=run_id,
        )
        db.add(pipeline_run)
        db.flush()

    if pipeline and pipeline_run.pipeline_id != pipeline.id:
        pipeline_run.pipeline_id = pipeline.id

    pipeline_run.run_name = payload.get("runName") or pipeline_run.run_name
    pipeline_run.latest_event_type = payload.get("event")
    pipeline_run.status = derive_run_status(payload)

    pipeline_run.script_name = workflow.get("scriptName") or pipeline_run.script_name
    pipeline_run.script_file = workflow.get("scriptFile") or pipeline_run.script_file
    pipeline_run.command_line = workflow.get("commandLine") or pipeline_run.command_line
    pipeline_run.profile = workflow.get("profile") or pipeline_run.profile
    pipeline_run.container_engine = workflow.get("containerEngine") or pipeline_run.container_engine

    pipeline_run.project_dir = workflow.get("projectDir") or pipeline_run.project_dir
    pipeline_run.launch_dir = workflow.get("launchDir") or pipeline_run.launch_dir
    pipeline_run.output_dir = workflow.get("outputDir") or pipeline_run.output_dir
    pipeline_run.work_dir = workflow.get("workDir") or pipeline_run.work_dir
    pipeline_run.user_name = workflow.get("userName") or pipeline_run.user_name

    start_obj = workflow.get("start")
    complete_obj = workflow.get("complete")
    pipeline_run.started_at = payload.get("utcTime") if payload.get("event") == "started" else pipeline_run.started_at
    pipeline_run.completed_at = payload.get("utcTime") if payload.get("event") == "completed" else pipeline_run.completed_at
    pipeline_run.duration_ms = workflow.get("duration") or pipeline_run.duration_ms

    pipeline_run.success = workflow.get("success") if workflow.get("success") is not None else pipeline_run.success
    pipeline_run.exit_status = workflow.get("exitStatus") if workflow.get("exitStatus") is not None else pipeline_run.exit_status
    pipeline_run.error_message = workflow.get("errorMessage") or pipeline_run.error_message
    pipeline_run.error_report = workflow.get("errorReport") or pipeline_run.error_report

    pipeline_run.total_count = stats.get("totalCount", pipeline_run.total_count or 0)
    pipeline_run.succeeded_count = stats.get("succeededCount", pipeline_run.succeeded_count or 0)
    pipeline_run.failed_count = stats.get("failedCount", pipeline_run.failed_count or 0)
    pipeline_run.running_count = stats.get("runningCount", pipeline_run.running_count or 0)
    pipeline_run.pending_count = stats.get("pendingCount", pipeline_run.pending_count or 0)
    pipeline_run.submitted_count = stats.get("submittedCount", pipeline_run.submitted_count or 0)
    pipeline_run.cached_count = stats.get("cachedCount", pipeline_run.cached_count or 0)
    pipeline_run.progress_percent = compute_progress_percent(stats)

    if parameters:
        pipeline_run.parameters = parameters

    if workflow:
        pipeline_run.workflow_metadata = workflow

    return pipeline_run


def insert_pipeline_run_event(payload: dict, db: Session, pipeline_run: PipelineRun) -> PipelineRunEvent:
    run_event = PipelineRunEvent(
        pipeline_run_id=pipeline_run.id,
        run_id=payload.get("runId"),
        run_name=payload.get("runName"),
        event_type=payload.get("event"),
        utc_time=payload.get("utcTime"),
        payload=payload,
    )
    db.add(run_event)
    return run_event


def upsert_pipeline_task(payload: dict, db: Session, pipeline_run: PipelineRun) -> Optional[PipelineTask]:
    trace = payload.get("trace")
    if not trace:
        return None

    task_id = trace.get("task_id")
    if task_id is None:
        return None

    task = (
        db.query(PipelineTask)
        .filter(PipelineTask.run_id == pipeline_run.run_id, PipelineTask.task_id == task_id)
        .first()
    )

    if not task:
        task = PipelineTask(
            pipeline_run_id=pipeline_run.id,
            run_id=pipeline_run.run_id,
            task_id=task_id,
        )
        db.add(task)
        db.flush()

    task.task_hash = trace.get("hash") or task.task_hash
    task.process_name = trace.get("process") or task.process_name
    task.task_name = trace.get("name") or task.task_name
    task.tag = trace.get("tag") or task.tag

    task.status = trace.get("status") or task.status
    task.attempt = trace.get("attempt") if trace.get("attempt") is not None else task.attempt
    task.exit_code = trace.get("exit") if trace.get("exit") is not None else task.exit_code

    task.container = trace.get("container") or task.container
    task.workdir = trace.get("workdir") or task.workdir

    task.cpus = trace.get("cpus") if trace.get("cpus") is not None else task.cpus
    task.memory_bytes = trace.get("memory") if trace.get("memory") is not None else task.memory_bytes
    task.disk_bytes = trace.get("disk") if trace.get("disk") is not None else task.disk_bytes
    task.time_ms = trace.get("time") if trace.get("time") is not None else task.time_ms

    task.submit_ts = str(trace.get("submit")) if trace.get("submit") is not None else task.submit_ts
    task.start_ts = str(trace.get("start")) if trace.get("start") is not None else task.start_ts
    task.complete_ts = str(trace.get("complete")) if trace.get("complete") is not None else task.complete_ts

    task.script = trace.get("script") or task.script

    return task


def upsert_process_stats(payload: dict, db: Session, pipeline_run: PipelineRun) -> None:
    metadata = payload.get("metadata") or {}
    workflow = metadata.get("workflow") or {}
    stats = workflow.get("stats") or {}
    processes = stats.get("processes") or []

    for process in processes:
        process_name = process.get("name")
        if not process_name:
            continue

        row = (
            db.query(PipelineRunProcessStat)
            .filter(
                PipelineRunProcessStat.run_id == pipeline_run.run_id,
                PipelineRunProcessStat.process_name == process_name,
            )
            .first()
        )

        if not row:
            row = PipelineRunProcessStat(
                pipeline_run_id=pipeline_run.id,
                run_id=pipeline_run.run_id,
                process_name=process_name,
            )
            db.add(row)
            db.flush()

        row.process_index = process.get("index")
        row.task_name = process.get("taskName")
        row.process_hash = process.get("hash")

        row.pending_count = process.get("pending", 0)
        row.submitted_count = process.get("submitted", 0)
        row.running_count = process.get("running", 0)
        row.succeeded_count = process.get("succeeded", 0)
        row.cached_count = process.get("cached", 0)
        row.failed_count = process.get("failed", 0)
        row.aborted_count = process.get("aborted", 0)
        row.ignored_count = process.get("ignored", 0)
        row.retries_count = process.get("retries", 0)
        row.completed_count = process.get("completedCount", 0)
        row.total_count = process.get("totalCount", 0)

        row.terminated = process.get("terminated")
        row.errored = process.get("errored")

        row.peak_running = process.get("peakRunning")
        row.peak_cpus = process.get("peakCpus")
        row.peak_memory_bytes = process.get("peakMemory")


def upsert_artifacts(db: Session, pipeline_run: PipelineRun) -> None:
    artifacts = discover_artifacts(pipeline_run.output_dir)
    for artifact in artifacts:
        exists = (
            db.query(PipelineRunArtifact)
            .filter(
                PipelineRunArtifact.run_id == pipeline_run.run_id,
                PipelineRunArtifact.artifact_type == artifact["artifact_type"],
                PipelineRunArtifact.file_path == artifact["file_path"],
            )
            .first()
        )
        if exists:
            exists.file_name = artifact["file_name"]
            exists.content_type = artifact["content_type"]
            exists.size_bytes = artifact["size_bytes"]
            continue

        row = PipelineRunArtifact(
            pipeline_run_id=pipeline_run.id,
            run_id=pipeline_run.run_id,
            artifact_type=artifact["artifact_type"],
            file_name=artifact["file_name"],
            file_path=artifact["file_path"],
            content_type=artifact["content_type"],
            size_bytes=artifact["size_bytes"],
        )
        db.add(row)


def process_nextflow_event(payload: Dict[str, Any], db: Session) -> None:
    pipeline = get_or_create_pipeline(payload, db)
    pipeline_run = upsert_pipeline_run(payload, db, pipeline)

    if pipeline_run is None:
        db.commit()
        return

    insert_pipeline_run_event(payload, db, pipeline_run)
    upsert_pipeline_task(payload, db, pipeline_run)
    upsert_process_stats(payload, db, pipeline_run)

    event_type = payload.get("event")
    if event_type == "completed":
        upsert_artifacts(db, pipeline_run)

    db.commit()