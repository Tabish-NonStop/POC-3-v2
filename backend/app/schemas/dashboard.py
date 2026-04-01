from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class PipelineResponse(BaseModel):
    id: int
    name: str
    script_name: Optional[str] = None
    script_path: str
    project_dir: Optional[str] = None

    class Config:
        from_attributes = True


class PipelineRunResponse(BaseModel):
    id: int
    pipeline_id: int
    run_id: str
    run_name: Optional[str] = None
    status: str
    latest_event_type: Optional[str] = None
    script_name: Optional[str] = None
    script_file: Optional[str] = None
    command_line: Optional[str] = None
    profile: Optional[str] = None
    container_engine: Optional[str] = None
    project_dir: Optional[str] = None
    launch_dir: Optional[str] = None
    output_dir: Optional[str] = None
    work_dir: Optional[str] = None
    user_name: Optional[str] = None
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    duration_ms: Optional[int] = None
    success: Optional[bool] = None
    exit_status: Optional[int] = None
    error_message: Optional[str] = None
    error_report: Optional[str] = None
    total_count: Optional[int] = 0
    succeeded_count: Optional[int] = 0
    failed_count: Optional[int] = 0
    running_count: Optional[int] = 0
    pending_count: Optional[int] = 0
    submitted_count: Optional[int] = 0
    cached_count: Optional[int] = 0
    progress_percent: Optional[float] = 0.0
    parameters: Optional[Dict[str, Any]] = None
    workflow_metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


class PipelineRunEventResponse(BaseModel):
    id: int
    pipeline_run_id: int
    run_id: str
    run_name: Optional[str] = None
    event_type: Optional[str] = None
    utc_time: Optional[str] = None
    payload: Dict[str, Any]

    class Config:
        from_attributes = True


class PipelineTaskResponse(BaseModel):
    id: int
    pipeline_run_id: int
    run_id: str
    task_id: int
    task_hash: Optional[str] = None
    process_name: Optional[str] = None
    task_name: Optional[str] = None
    tag: Optional[str] = None
    status: Optional[str] = None
    attempt: Optional[int] = None
    exit_code: Optional[int] = None
    container: Optional[str] = None
    workdir: Optional[str] = None
    cpus: Optional[int] = None
    memory_bytes: Optional[int] = None
    disk_bytes: Optional[int] = None
    time_ms: Optional[int] = None
    submit_ts: Optional[str] = None
    start_ts: Optional[str] = None
    complete_ts: Optional[str] = None
    script: Optional[str] = None

    class Config:
        from_attributes = True


class PipelineRunProcessStatResponse(BaseModel):
    id: int
    pipeline_run_id: int
    run_id: str
    process_index: Optional[int] = None
    process_name: str
    task_name: Optional[str] = None
    process_hash: Optional[str] = None
    pending_count: Optional[int] = 0
    submitted_count: Optional[int] = 0
    running_count: Optional[int] = 0
    succeeded_count: Optional[int] = 0
    cached_count: Optional[int] = 0
    failed_count: Optional[int] = 0
    aborted_count: Optional[int] = 0
    ignored_count: Optional[int] = 0
    retries_count: Optional[int] = 0
    completed_count: Optional[int] = 0
    total_count: Optional[int] = 0
    terminated: Optional[bool] = None
    errored: Optional[bool] = None
    peak_running: Optional[int] = None
    peak_cpus: Optional[int] = None
    peak_memory_bytes: Optional[int] = None

    class Config:
        from_attributes = True


class PipelineRunArtifactResponse(BaseModel):
    id: int
    pipeline_run_id: int
    run_id: str
    artifact_type: str
    file_name: str
    file_path: str
    content_type: Optional[str] = None
    size_bytes: Optional[int] = None

    class Config:
        from_attributes = True