'use client'

import { useState, type ChangeEvent } from 'react'
import type { ServerMetric } from '../api/metrics'
import {
  ResponsiveContainer,
  LineChart,
  XAxis,
  YAxis,
  Tooltip,
  Line,
  Legend
} from 'recharts'

type ServerMetricsChartProps = {
  metrics: ServerMetric[]
}

type HistoryFilterOption = 'all' | '10_min' | '5_min'

const dateFormatter = new Intl.DateTimeFormat('ru-RU', {
  hour: '2-digit',
  minute: '2-digit',
  timeZone: 'UTC'
})

const periodMs = {
    '5_min': 300000,
    '10_min': 600000
}

function formatMetricTime(value: string): string {
    return dateFormatter.format(new Date(value))
}

export default function ServerMetricsChart({ metrics }: ServerMetricsChartProps) {
  const [filter, setFilter] = useState<HistoryFilterOption>('all')

  const filteredMetrics = getFilteredMetrics()

  function getFilteredMetrics() {
    if (metrics.length === 0) {
      return []
    } else if (filter === 'all') {
      return metrics
    } else {
      const lastMeasuredAtMs = new Date(metrics[metrics.length - 1].measuredAt).getTime()

      const startTimeMs = lastMeasuredAtMs - periodMs[filter]

        return metrics.filter(item => new Date(item.measuredAt).getTime() >= startTimeMs)
      }  
  }

  function isHistoryFilter(value: string): value is HistoryFilterOption {
    return value === 'all' || value === '10_min' || value === '5_min'
  }
  
  function handleChangeHistoryFilter(event: ChangeEvent<HTMLSelectElement>) {
    const value = event.currentTarget.value

    if (isHistoryFilter(value)) {
      setFilter(value)
    }
  }

  return (
    <section>
      <h2>История нагрузки сервера</h2>

      <select value={filter} onChange={handleChangeHistoryFilter}>
        <option value="all">Вся история</option>
        <option value="10_min">Последние 10 минут</option>
        <option value="5_min">Последние 5 минут</option>
      </select>
      
      <p>Время UTC</p>
      {
        metrics.length > 0
            ? <ResponsiveContainer width="100%" height={280}>
                <LineChart data={filteredMetrics}>
                    <XAxis tickFormatter={formatMetricTime} dataKey="measuredAt"/>
                    <YAxis domain={[0, 100]}/>
                    <Tooltip
                      contentStyle={{
                        backgroundColor: '#1e2029',
                        border: '1px solid #333541',
                        borderRadius: 8,
                      }}
                      labelStyle={{ color: '#f3f4f6' }}
                      labelFormatter={(label) => formatMetricTime(String(label))}
                    />
                    <Line name='Загрузка CPU' unit='%' dataKey="cpuUsage" stroke="#c084fc" type="linear"/>
                    <Line name='Использование памяти' unit='%' dataKey="memoryUsage" stroke="#59df1c" type="linear"/>
                    <Legend />
                </LineChart>
            </ResponsiveContainer>
            : <p>История метрик пока отсутствует</p>
      }
    </section>
  )
}