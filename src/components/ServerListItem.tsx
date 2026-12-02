import Link from "next/link"

export type ServerListProps = {
    itemId: number,
    title: string,
    status: string,
}

export default function ServerListItem({itemId, title, status}: ServerListProps) {
    return (
        <li className="server-item">
            <p className="server-item-title">Название: {title}</p>
            <p className="server-item-status">Статус: {status}</p>
            <Link className="server-item-link" href={`/servers/${itemId}`}>Посмотреть детали сервера</Link>
        </li>
    )
}