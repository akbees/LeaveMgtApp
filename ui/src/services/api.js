import axios from 'axios'

export const ACCESS_TOKEN_KEY = 'accessToken'
export const REFRESH_TOKEN_KEY = 'refreshToken'

export function clearAuthTokens() {
    localStorage.removeItem(ACCESS_TOKEN_KEY)
    localStorage.removeItem(REFRESH_TOKEN_KEY)
}

const api = axios.create({
    baseURL: '/api',
})

export function withAccessToken(accessToken, config = {}) {
    if (accessToken) {
        return {
            ...config,
            headers: {
                ...config.headers,
                Authorization: `Bearer ${accessToken}`,
            },
        }
    }

    return config
}

export function getAccessTokenClaims(accessToken) {
    if (!accessToken) return null

    try {
        const payload = accessToken.split('.')[1]
        const normalized = payload.replace(/-/g, '+').replace(/_/g, '/')
        const decoded = window.atob(normalized)
        return JSON.parse(decoded)
    } catch {
        return null
    }
}

export default api