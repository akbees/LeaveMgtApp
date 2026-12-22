import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api, {
  ACCESS_TOKEN_KEY,
  withAccessToken,
} from '../services/api.js'

export function NewRequestPage() {
  const navigate = useNavigate()
  const [leaveTypes, setLeaveTypes] = useState([])
  const [managers, setManagers] = useState([])
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isSubmitting, setIsSubmitting] = useState(false)

  useEffect(() => {
    async function loadOptions() {
      const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY)

      try {
        const [leaveTypesResponse, managersResponse] = await Promise.all([
          api.get('/leave-types/'),
          api.get('/managers/', withAccessToken(accessToken)),
        ])

        setLeaveTypes(leaveTypesResponse.data.leaveTypes)
        setManagers(managersResponse.data.managers)
      } catch (requestError) {
        setError(
          requestError.response?.data
            ? JSON.stringify(requestError.response.data)
            : 'Could not load leave request options.',
        )
      } finally {
        setIsLoading(false)
      }
    }

    loadOptions()
  }, [])

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setIsSubmitting(true)

    const formData = new FormData(event.currentTarget)
    const startDate = formData.get('startDate')
    const endDate = formData.get('endDate')
    const start = new Date(`${startDate}T00:00:00`)
    const end = new Date(`${endDate}T00:00:00`)
    const totalDays = formData.get('totalDays')
    const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY)

    try {
      await api.post(
        '/new-leave-request/',
        {
          leaveType: formData.get('leaveType'),
          StartDate: startDate,
          EndDate: endDate,
          TotalDays: totalDays,
          Reason: formData.get('reason'),
          approver: formData.get('approver'),
        },
        withAccessToken(accessToken),
      )
      navigate('/dashboard')
    } catch (requestError) {
      setError(
        requestError.response?.data
          ? JSON.stringify(requestError.response.data.TotalDays)
          : 'Could not submit the leave request.',
      )
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <section className="form-page">
      <form className="form-card" onSubmit={handleSubmit}>
        <h1>New leave request</h1>
        <p>Enter the details for your time off.</p>

        {error && <p role="alert">{error}</p>}

        <label htmlFor="leaveType">Leave type</label>
        <select id="leaveType" name="leaveType" required defaultValue="" disabled={isLoading}>
          <option value="" disabled>Select a leave type</option>
          {leaveTypes.map((leaveType) => (
            <option key={leaveType.id} value={leaveType.id}>
              {leaveType.name}
            </option>
          ))}
        </select>

        <label htmlFor="approver">Manager</label>
        <select id="approver" name="approver" required defaultValue="" disabled={isLoading}>
          <option value="" disabled>Select a manager</option>
          {managers.map((manager) => (
            <option key={manager.id} value={manager.id}>
              {manager.first_name} {manager.last_name} - {manager.department}
            </option>
          ))}
        </select>

        <label htmlFor="startDate">Start date</label>
        <input id="startDate" name="startDate" type="date" required />

        <label htmlFor="endDate">End date</label>
        <input id="endDate" name="endDate" type="date" required />

        <label htmlFor="totalDays">Total Days</label>
        <input id="totalDays" name="totalDays" type="number" required />

        <label htmlFor="reason">Reason</label>
        <textarea id="reason" name="reason" rows="4" required />

        <div className="form-actions">
          <Link className="cancel-button" to="/dashboard">Cancel</Link>
          <button type="submit" disabled={isLoading || isSubmitting}>
            {isSubmitting ? 'Submitting...' : 'Submit request'}
          </button>
        </div>
      </form>
    </section>
  )
}