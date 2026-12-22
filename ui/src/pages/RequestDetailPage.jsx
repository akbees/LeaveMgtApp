import { useEffect, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import api, {
    ACCESS_TOKEN_KEY,
    getAccessTokenClaims,
    withAccessToken,
} from '../services/api.js'

export function RequestDetailPage() {
    const { requestId } = useParams()
    const [leaveRequest, setLeaveRequest] = useState(null)
    const [comment, setComment] = useState('')
    const [error, setError] = useState('')
    const [isLoading, setIsLoading] = useState(true)
    const [isSubmitting, setIsSubmitting] = useState(false)

    const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY)
    const claims = getAccessTokenClaims(accessToken)
    const isManager = claims?.role === 'manager'

    useEffect(() => {
        if (!accessToken) return
        if (leaveRequest === null) {
            loadRequest()
        }
    }, [accessToken, requestId])

    async function loadRequest() {
        try {
            const response = await api.get(
                `/leave-request/${requestId}/`,
                withAccessToken(accessToken),
            )
            setLeaveRequest(response.data.leaveRequest)
        } catch (requestError) {
            setError(
                requestError.response?.data
                    ? JSON.stringify(requestError.response.data)
                    : 'Could not load this leave request.',
            )
        } finally {
            setIsLoading(false)
        }
    }
    async function handleDecision(status) {
        setError('')
        setIsSubmitting(true)

        try {
            const response = await api.post(
                '/make-decision/',
                {
                    RequestDecisionId: leaveRequest.decision.id,
                    status,
                    comment,
                },
                withAccessToken(accessToken),
            )

            setLeaveRequest((current) => ({
                ...current,
                decision: {
                    ...current.decision,
                    ...response.data.requestDecision,
                },
            }))
        } catch (requestError) {
            setError(
                requestError.response?.data
                    ? JSON.stringify(requestError.response.data)
                    : 'Could not submit the decision.',
            )
        } finally {
            setIsSubmitting(false)
        }
    }

    if (!accessToken) return <Navigate to="/login" replace />
    // if (!isManager) return <Navigate to="/dashboard" replace />
    if (isLoading) return <p>Loading leave request...</p>

    if (!leaveRequest) {
        return (
            <section className="form-page">
                <div className="form-card">
                    {error && <p role="alert">{error}</p>}
                    <Link to="/dashboard">Back to dashboard</Link>
                </div>
            </section>
        )
    }

    const isPending = leaveRequest.decision?.status === 'pending'
    const employeeName = [
        leaveRequest.employee?.first_name,
        leaveRequest.employee?.last_name,
    ]
        .filter(Boolean)
        .join(' ')

    return (
        <section className="form-page">
            <article className="form-card">
                <h1>Leave request #{leaveRequest.id}</h1>

                {error && <p role="alert">{error}</p>}

                {employeeName && <p>Employee: {employeeName}</p>}
                <p>Leave type: {leaveRequest.leave_type.name}</p>
                <p>
                    Permitted days per year:{' '}
                    {leaveRequest.leave_type.permitted_days_per_year}
                </p>
                <p>
                    Dates: {leaveRequest.start_date} to {leaveRequest.end_date}
                </p>
                <p>Total days: {leaveRequest.total_days}</p>
                <p>Reason: {leaveRequest.reason}</p>
                <p>Status: {leaveRequest.decision?.status}</p>

                {isPending && isManager && (
                    <>
                        <label htmlFor="decisionComment">Comment</label>
                        <textarea
                            id="decisionComment"
                            rows="4"
                            value={comment}
                            onChange={(event) => setComment(event.target.value)}
                        />

                        <div className="form-actions">
                            <button
                                type="button"
                                disabled={isSubmitting}
                                onClick={() => handleDecision('rejected')}
                            >
                                Reject
                            </button>
                            <button
                                type="button"
                                disabled={isSubmitting}
                                onClick={() => handleDecision('approved')}
                            >
                                Approve
                            </button>
                        </div>
                    </>
                )}

                <Link className="cancel-button" to="/dashboard">
                    Back to dashboard
                </Link>
            </article>
        </section>
    )
}