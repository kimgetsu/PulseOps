import Link from "next/link"
import { getServerById } from "../../../api/servers"
import { notFound } from "next/navigation"
import { getServerMetrics } from "../../../api/metrics"
import ServerCpuChart from "../../../components/ServerMetricsChart"

type ServerDetailPageProps = {
    params: Promise<{id: string}>
}

export default async function ServerDetailPage( {params}: ServerDetailPageProps ) {
    const { id } = await params

    const normalizedId = Number(id)

    if (!Number.isInteger(normalizedId) || normalizedId <= 0) {
        notFound()
    }

    const server = await getServerById(normalizedId)

    if (server === undefined) {
        notFound()
    }

    const history = await getServerMetrics(normalizedId)

    return (
        <>
            <Link href="/" className="server-back">
                ← К списку серверов
            </Link>

            <h1>{server.title}</h1>

            <p className="server-status">Статус: {server.status}</p>

            <div className="server-metrics">
                <div className="server-metric">
                    <p className="server-metric-label">Загрузка CPU:</p>
                    <p className="server-metric-value">
                    {server.cpuUsage !== null ? `${server.cpuUsage}%` : '-'}
                    </p>
                </div>

                <div className="server-metric">
                    <p className="server-metric-label">Использование памяти:</p>
                    <p className="server-metric-value">
                    {server.memoryUsage !== null ? `${server.memoryUsage}%` : '-'}
                    </p>
                </div>
            </div>

            <ServerCpuChart metrics={history}/>

            <section className="server-description">
                <h2>Описание</h2>
                <p>{server.description !== null ? server.description : 'Описание отсутствует'}</p>
            </section>
        </>
    )
}