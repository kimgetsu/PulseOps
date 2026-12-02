export type ServerMetric = {
    measuredAt: string,
    cpuUsage: number | null,
    memoryUsage: number | null
}

export const mockServerMetrics: ServerMetric[] = [
    {
        measuredAt: '2026-11-26T12:00:00Z',
        cpuUsage: 40,
        memoryUsage: 15 
    },
    {
        measuredAt: '2026-11-26T12:05:00Z',
        cpuUsage: 12,
        memoryUsage: 17 
    },
    {
        measuredAt: '2026-11-26T12:10:00Z',
        cpuUsage: 0,
        memoryUsage: null
    },
    {
        measuredAt: '2026-11-26T12:15:00Z',
        cpuUsage: 25,
        memoryUsage: 20
    },
    {
        measuredAt: '2026-11-26T12:20:00Z',
        cpuUsage: 31,
        memoryUsage: 17
    },
]

export async function getServerMetrics(serverId: number): Promise<ServerMetric[]> {
    await new Promise(resolve => {
        setTimeout(resolve, 1000)
    })

    if (serverId === 1) {
        return mockServerMetrics
    } else {
        return []
    }
}