import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api from '../services/api.js'

export function RegisterPage() {
    const navigate = useNavigate()
    const [departments, setDepartments] = useState([])
    const [isLoadingDepartments, setIsLoadingDepartments] = useState(true)
    const [isSubmitting, setIsSubmitting] = useState(false)
    const [error, setError] = useState('')

    useEffect(() => {
        loadDepartments()
    }, [])

    async function loadDepartments() {
        try {
            const response = await api.get('/departments/')
            setDepartments(response.data.departments)
        } catch (requestError) {
            const message = requestError.response?.data
                ? JSON.stringify(requestError.response.data)
                : 'Could not load departments. Check the API connection and try again.'
            setError(message)
        } finally {
            setIsLoadingDepartments(false)
        }
    }

    async function handleSubmit(event) {
        event.preventDefault()
        setError('')
        setIsSubmitting(true)

        const formData = new FormData(event.currentTarget)

        try {
            await api.post('/auth/register/', {
                first_name: formData.get('first_name'),
                last_name: formData.get('last_name'),
                email: formData.get('email'),
                password: formData.get('password'),
                department: formData.get('department'),
            })

            navigate('/login')
        } catch (requestError) {
            const message = requestError.response?.data
                ? JSON.stringify(requestError.response.data)
                : 'Could not register. Check the API connection and try again.'
            setError(message)
        } finally {
            setIsSubmitting(false)
        }
    }

    return (
        <section className="form-page">
            <form className="form-card" onSubmit={handleSubmit}>
                <h1>Create an account</h1>
                <p>Enter your details to get started.</p>

                {error && <p role="alert">{error}</p>}

                <label htmlFor="first_name">First name</label>
                <input
                    id="first_name"
                    name="first_name"
                    type="text"
                    autoComplete="given-name"
                    required
                />

                <label htmlFor="last_name">Last name</label>
                <input
                    id="last_name"
                    name="last_name"
                    type="text"
                    autoComplete="family-name"
                    required
                />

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
                    autoComplete="new-password"
                    required
                />

                <label htmlFor="department">Department</label>
                <select
                    id="department"
                    name="department"
                    defaultValue=""
                    required
                    disabled={isLoadingDepartments || departments.length === 0}
                >
                    <option value="" disabled>
                        {isLoadingDepartments ? 'Loading departments…' : 'Select a department'}
                    </option>
                    {departments.map((department) => (
                        <option key={department.id} value={department.id}>
                            {department.name}
                        </option>
                    ))}
                </select>

                <button
                    type="submit"
                    disabled={isSubmitting || isLoadingDepartments || departments.length === 0}
                >
                    {isSubmitting ? 'Registering…' : 'Register'}
                </button>

                <p className="form-link">
                    Already registered? <Link to="/login">Log in</Link>
                </p>
            </form>
        </section>
    )
}