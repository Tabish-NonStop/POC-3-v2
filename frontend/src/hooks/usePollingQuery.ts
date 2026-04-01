import { useCallback, useEffect, useRef, useState } from 'react';
import { POLL_INTERVAL_MS } from '../api/client';

interface UsePollingQueryOptions<T> {
  enabled?: boolean;
  intervalMs?: number;
  initialData?: T;
}

export function usePollingQuery<T>(
  fetcher: () => Promise<T>,
  options: UsePollingQueryOptions<T> = {}
) {
  const {
    enabled = true,
    intervalMs = POLL_INTERVAL_MS,
    initialData
  } = options;

  const [data, setData] = useState<T | undefined>(initialData);
  const [isLoading, setIsLoading] = useState<boolean>(enabled);
  const [error, setError] = useState<string>('');
  const intervalRef = useRef<number | null>(null);

  const execute = useCallback(async () => {
    try {
      setError('');
      if (data === undefined) setIsLoading(true);
      const nextData = await fetcher();
      setData(nextData);
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Something went wrong while fetching data.';
      setError(message);
    } finally {
      setIsLoading(false);
    }
  }, [fetcher, data]);

  useEffect(() => {
    if (!enabled) return;

    void execute();
    intervalRef.current = window.setInterval(() => {
      void execute();
    }, intervalMs);

    return () => {
      if (intervalRef.current) window.clearInterval(intervalRef.current);
    };
  }, [enabled, execute, intervalMs]);

  return {
    data,
    isLoading,
    error,
    refetch: execute
  };
}
