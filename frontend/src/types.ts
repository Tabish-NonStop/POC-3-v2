export type Status =
  | 'RUNNING'
  | 'COMPLETED'
  | 'FAILED'
  | 'PENDING'
  | 'QUEUED'
  | 'CANCELLED'
  | 'UNKNOWN'
  | string;

export interface Pipeline {
  id: string;
  name: string;
  latestStatus: Status;
  totalRuns?: number;
  activeRuns?: number;
  lastUpdated?: string;
  raw?: Record<string, unknown>;
}

export interface Run {
  id: string;
  pipelineId?: string;
  pipelineName?: string;
  name?: string;
  status: Status;
  startedAt?: string;
  completedAt?: string;
  duration?: string;
  progress?: number;
  raw?: Record<string, unknown>;
}

export interface Task {
  id: string;
  processName?: string;
  status: Status;
  hash?: string;
  tag?: string;
  workDir?: string;
  attempt?: number | string;
  startedAt?: string;
  completedAt?: string;
  raw?: Record<string, unknown>;
}

export interface ProcessStat {
  processName: string;
  total?: number;
  running?: number;
  completed?: number;
  failed?: number;
  pending?: number;
  raw?: Record<string, unknown>;
}

export interface EventItem {
  id: string;
  type?: string;
  timestamp?: string;
  message?: string;
  status?: Status;
  raw?: Record<string, unknown>;
}

export interface Artifact {
  id: string;
  name?: string;
  type?: string;
  path?: string;
  url?: string;
  size?: string | number;
  raw?: Record<string, unknown>;
}

export interface RunDetails {
  run: Run;
  tasks: Task[];
  processStats: ProcessStat[];
  events: EventItem[];
  artifacts: Artifact[];
}
