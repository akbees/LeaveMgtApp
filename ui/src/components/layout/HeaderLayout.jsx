import { Link, useNavigate } from 'react-router-dom'
import pageLogo from '../../assets/logo-vector.jpg'
import api, {
    ACCESS_TOKEN_KEY,
    REFRESH_TOKEN_KEY,
    clearAuthTokens,
    getAccessTokenClaims,
    withAccessToken,
} from '../../services/api.js'

export function HeaderLayout() {
    const navigate = useNavigate()
    const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY)
    const refreshToken = localStorage.getItem(REFRESH_TOKEN_KEY)
    const claims = getAccessTokenClaims(accessToken)

    async function handleLogout(event) {
        event.preventDefault()

        try {
            if (accessToken && refreshToken) {
                await api.post(
                    '/auth/logout/',
                    { refresh: refreshToken },
                    withAccessToken(accessToken),
                )
            }
        } finally {
            clearAuthTokens()
            navigate('/login')
        }
    }

    return (
        <header className="app-header">
            <Link className="brand" to="/dashboard">
                <img src={pageLogo} className="brand-mark" alt="applogo" />
            </Link>

            <div className="user-controls">
                <span className="account-email">{claims?.email || 'Account'}</span>
                <details className="account-menu">
                    <summary>Account ▾</summary>
                    <div className="account-dropdown">
                        <Link to="/login" onClick={handleLogout}>Log out</Link>
                    </div>
                </details>
            </div>
        </header>
    );
}