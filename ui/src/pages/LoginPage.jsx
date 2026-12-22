import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api, {
    ACCESS_TOKEN_KEY,
    REFRESH_TOKEN_KEY,
} from '../services/api.js'

export function LoginPage() {
    const navigate = useNavigate()
    const [error, setError] = useState('')
    const [isSubmitting, setIsSubmitting] = useState(false)

    async function handleSubmit(event) {
        event.preventDefault()
        setError('')
        setIsSubmitting(true)

        const formData = new FormData(event.currentTarget)

        try {
            const response = await api.post('/auth/login/', {
                email: formData.get('email'),
                password: formData.get('password'),
            })

            localStorage.setItem(ACCESS_TOKEN_KEY, response.data.access)
            localStorage.setItem(REFRESH_TOKEN_KEY, response.data.refresh)

            navigate('/dashboard')
        } catch (requestError) {
            const message = requestError.response?.data
                ? JSON.stringify(requestError.response.data)
                : 'Could not log in. Check the API connection and try again.'
            setError(message)
        } finally {
            setIsSubmitting(false)
        }
    }

    return (
        <section className="form-page">
            <form className="form-card" onSubmit={handleSubmit}>
                <h1>Welcome back</h1>
                <p>Enter your email and password to continue.</p>

                {error && <p role="alert">{error}</p>}

                <label htmlFor="email">Email</label>
                <input
                    id="email"
                    name="email"
                    type="email"
                    autoComplete="email"
                    required
                />

                <label htmlFor="password">Password</label>
                <input
                    id="password"
                    name="password"
                    type="password"
                    value={"Secretk@y"}
                    autoComplete="current-password"
                    required
                />

                <button type="submit" disabled={isSubmitting}>
                    {isSubmitting ? 'Logging in…' : 'Log in'}
                </button>

                <p className="form-link">
                    New here? <Link to="/register">Create an account</Link>
                </p>
            </form>
        </section>
    )
}