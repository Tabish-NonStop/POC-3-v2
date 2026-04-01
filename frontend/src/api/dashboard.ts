import { apiClient } from './client';
import {
  normalizeArtifacts,
  normalizeEvents,
  normalizePipelines,
  normalizeProcessStats,
  normalizeRun,
  normalizeRuns,
  normalizeTasks
} from './normalizers';
import type { Artifact, EventItem, Pipeline, ProcessStat, Run, RunDetails, Task } from '../types';

export async function getPipelines(): Promise<Pipeline[]> {
  const response = await apiClient.get('/api/v1/dashboard/pipelines');
  return normalizePipelines(response.data);
}

export async function getRuns(): Promise<Run[]> {
  const response = await apiClient.get('/api/v1/dashboard/runs');
  return normalizeRuns(response.data);
}

export async function getActiveRuns(): Promise<Run[]> {
  const response = await apiClient.get('/api/v1/dashboard/runs/active');
  return normalizeRuns(response.data);
}

export async function getRun(runId: string): Promise<Run> {
  const response = await apiClient.get(`/api/v1/dashboard/runs/${runId}`);
  return normalizeRun(response.data);
}

export async function getRunTasks(runId: string): Promise<Task[]> {
  const response = await apiClient.get(`/api/v1/dashboard/runs/${runId}/tasks`);
  return normalizeTasks(response.data);
}

export async function getRunProcessStats(runId: string): Promise<ProcessStat[]> {
  const response = await apiClient.get(`/api/v1/dashboard/runs/${runId}/process-stats`);
  return normalizeProcessStats(response.data);
}

export async function getRunEvents(runId: string): Promise<EventItem[]> {
  const response = await apiClient.get(`/api/v1/dashboard/runs/${runId}/events`);
  return normalizeEvents(response.data);
}

export async function getRunArtifacts(runId: string): Promise<Artifact[]> {
  const response = await apiClient.get(`/api/v1/dashboard/runs/${runId}/artifacts`);
  return normalizeArtifacts(response.data);
}

export async function getRunDetails(runId: string): Promise<RunDetails> {
  const [run, tasks, processStats, events, artifacts] = await Promise.all([
    getRun(runId),
    getRunTasks(runId),
    getRunProcessStats(runId),
    getRunEvents(runId),
    getRunArtifacts(runId)
  ]);

  return { run, tasks, processStats, events, artifacts };
}
