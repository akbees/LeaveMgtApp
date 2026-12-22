import { Link } from 'react-router-dom'

export function NewRequestPage() {
    return (
        <main>
            <h1>Error 404</h1>
            <p>Requested page not found!</p>
            <Link to="/">Back to dashboard</Link>
        </main>
    )
}