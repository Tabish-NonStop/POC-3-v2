import type {
  Artifact,
  EventItem,
  Pipeline,
  ProcessStat,
  Run,
  Status,
  Task
} from '../types';

type AnyRecord = Record<string, unknown>;

function asRecord(value: unknown): AnyRecord {
  return typeof value === 'object' && value !== null ? (value as AnyRecord) : {};
}

function asArray<T>(payload: unknown): T[] {
  if (Array.isArray(payload)) return payload as T[];
  const record = asRecord(payload);
  const candidates = ['items', 'data', 'results', 'pipelines', 'runs', 'tasks', 'events', 'artifacts', 'process_stats'];
  for (const key of candidates) {
    if (Array.isArray(record[key])) return record[key] as T[];
  }
  return [];
}

function readString(record: AnyRecord, keys: string[], fallback = ''): string {
  for (const key of keys) {
    const value = record[key];
    if (typeof value === 'string' && value.trim()) return value;
    if (typeof value === 'number') return String(value);
  }
  return fallback;
}

function readNumber(record: AnyRecord, keys: string[]): number | undefined {
  for (const key of keys) {
    const value = record[key];
    if (typeof value === 'number') return value;
    if (typeof value === 'string' && value.trim() && !Number.isNaN(Number(value))) return Number(value);
  }
  return undefined;
}

function normalizeStatus(value: unknown): Status {
  if (typeof value !== 'string' || !value.trim()) return 'UNKNOWN';
  return value.toUpperCase();
}

export function normalizePipelines(payload: unknown): Pipeline[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      id: readString(record, ['id', 'pipeline_id', 'name', 'pipelineName'], `pipeline-${index}`),
      name: readString(record, ['name', 'pipeline_name', 'pipelineName', 'id'], `Pipeline ${index + 1}`),
      latestStatus: normalizeStatus(record.status ?? record.latest_status ?? record.state),
      totalRuns: readNumber(record, ['total_runs', 'totalRuns', 'runs']),
      activeRuns: readNumber(record, ['active_runs', 'activeRuns']),
      lastUpdated: readString(record, ['last_updated', 'lastUpdated', 'updated_at']),
      raw: record
    };
  });
}

export function normalizeRuns(payload: unknown): Run[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      id: readString(record, ['id', 'run_id', 'runId', 'name'], `run-${index}`),
      pipelineId: readString(record, ['pipeline_id', 'pipelineId']),
      pipelineName: readString(record, ['pipeline_name', 'pipelineName']),
      name: readString(record, ['name', 'run_name', 'runName']),
      status: normalizeStatus(record.status ?? record.state),
      startedAt: readString(record, ['started_at', 'startedAt', 'start_time']),
      completedAt: readString(record, ['completed_at', 'completedAt', 'end_time']),
      duration: readString(record, ['duration']),
      progress: readNumber(record, ['progress']),
      raw: record
    };
  });
}

export function normalizeRun(payload: unknown): Run {
  const runs = normalizeRuns(Array.isArray(payload) ? payload : [payload]);
  return runs[0] ?? { id: 'unknown-run', status: 'UNKNOWN' };
}

export function normalizeTasks(payload: unknown): Task[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      id: readString(record, ['id', 'task_id', 'taskId', 'hash'], `task-${index}`),
      processName: readString(record, ['process_name', 'processName', 'name']),
      status: normalizeStatus(record.status ?? record.state),
      hash: readString(record, ['hash']),
      tag: readString(record, ['tag']),
      workDir: readString(record, ['work_dir', 'workDir']),
      attempt: readString(record, ['attempt']),
      startedAt: readString(record, ['started_at', 'startedAt']),
      completedAt: readString(record, ['completed_at', 'completedAt']),
      raw: record
    };
  });
}

export function normalizeProcessStats(payload: unknown): ProcessStat[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      processName: readString(record, ['process_name', 'processName', 'name'], `Process ${index + 1}`),
      total: readNumber(record, ['total']),
      running: readNumber(record, ['running']),
      completed: readNumber(record, ['completed']),
      failed: readNumber(record, ['failed']),
      pending: readNumber(record, ['pending']),
      raw: record
    };
  });
}

export function normalizeEvents(payload: unknown): EventItem[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      id: readString(record, ['id', 'event_id', 'eventId', 'timestamp'], `event-${index}`),
      type: readString(record, ['event_type', 'type', 'name']),
      timestamp: readString(record, ['timestamp', 'created_at', 'createdAt']),
      message: readString(record, ['message', 'description']),
      status: normalizeStatus(record.status ?? record.state),
      raw: record
    };
  });
}

export function normalizeArtifacts(payload: unknown): Artifact[] {
  return asArray<unknown>(payload).map((item, index) => {
    const record = asRecord(item);
    return {
      id: readString(record, ['id', 'artifact_id', 'artifactId', 'name'], `artifact-${index}`),
      name: readString(record, ['name', 'file_name', 'filename']),
      type: readString(record, ['type', 'artifact_type']),
      path: readString(record, ['path']),
      url: readString(record, ['url', 'download_url']),
      size: record.size as string | number | undefined,
      raw: record
    };
  });
}
