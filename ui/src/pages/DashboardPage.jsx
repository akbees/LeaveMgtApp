import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api, {
  ACCESS_TOKEN_KEY,
  getAccessTokenClaims,
  withAccessToken,
} from '../services/api.js'

const listTypes = ['myPending', 'myHistory', 'myAssigned']

function matchesUserId(userId, id) {
  return userId != null && id != null && String(userId) === String(id)
}

function filterList(activeList, leaveRequests, userId, currentYear) {

  const myPendingRequests = leaveRequests.filter(
    (request) =>
      matchesUserId(userId, request.employee?.user?.id) &&
      request.decision?.status === 'pending',
  )
  const myHistoryRequests = leaveRequests.filter(
    (request) =>
      matchesUserId(userId, request.employee?.user?.id) &&
      request.start_date?.slice(0, 4) === currentYear &&
      ['approved', 'rejected'].includes(request.decision?.status),
  )
  const assignedPendingRequests = leaveRequests.filter(
    (request) =>
      matchesUserId(userId, request.decision?.approver?.user?.id) &&
      request.decision?.status === 'pending',
  )

  const lists = {
    myPending: {
      title: 'My Pending Requests',
      requests: myPendingRequests,
    },
    myHistory: {
      title: 'My Leave History',
      requests: myHistoryRequests,
    },
    myAssigned: {
      title: 'Pending Requests Awaiting Response',
      requests: assignedPendingRequests,
    },
  }
  const selectedList = lists[activeList] ?? lists.myPending

  return {
    myPendingRequests,
    myHistoryRequests,
    assignedPendingRequests,
    listTitle: selectedList.title,
    filteredList: selectedList.requests,
  }
}

export function DashboardPage() {
  const [activeList, setActiveList] = useState(listTypes[0])
  const [leaveRequests, setLeaveRequests] = useState([])
  const [error, setError] = useState('')

  const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY)
  const claims = getAccessTokenClaims(accessToken)
  const userId = claims?.user_id
  const isManager = claims?.role === 'manager'
  const currentYear = String(new Date().getFullYear())

  const {
    myPendingRequests,
    myHistoryRequests,
    assignedPendingRequests,
    listTitle,
    filteredList,
  } = filterList(activeList, leaveRequests, userId, currentYear)

  useEffect(() => {
    if (!accessToken) return

    if (leaveRequests.length === 0) {
      loadLeaveRequests()
    }
  }, [accessToken])

  async function loadLeaveRequests() {
    try {
      setError('')
      const response = await api.get(
        '/leave-requests/',
        withAccessToken(accessToken),
      )
      setLeaveRequests(response.data.leaveRequests)
    } catch {
      setError('Could not load leave requests.')
    }
  }

  return (
    <section className="dashboard-page">
      <div className="dashboard-heading">
        <div>
          <h1>Dashboard</h1>
          <p>Here is an overview of your leave requests.</p>
        </div>
      </div>

      {error && <p role="alert">{error}</p>}

      <div className="summary-grid">
        <button
          className={`summary-card ${activeList === 'myPending' ? 'selected' : ''
            }`}
          type="button"
          aria-pressed={activeList === 'myPending'}
          onClick={() => setActiveList('myPending')}
        >
          <span>My Leave Requests</span>
          <strong>{myPendingRequests.length} Requests</strong>
        </button>

        <button
          className={`summary-card ${activeList === 'myHistory' ? 'selected' : ''
            }`}
          type="button"
          aria-pressed={activeList === 'myHistory'}
          onClick={() => setActiveList('myHistory')}
        >
          <span>My Leave History</span>
          <strong>{myHistoryRequests.length} Leaves</strong>
        </button>

        <div className="summary-card balance-card">
          <span>Leave Balance</span>
          <strong>-- days</strong>
          <small>Balance not available yet</small>
        </div>

        {isManager && (
          <button
            className={`summary-card ${activeList === 'myAssigned' ? 'selected' : ''
              }`}
            type="button"
            aria-pressed={activeList === 'myAssigned'}
            onClick={() => setActiveList('myAssigned')}
          >
            <span>Assigned Request</span>
            <strong>{assignedPendingRequests.length} Awaiting response</strong>
          </button>
        )}
      </div>

      <div className="request-list-heading">
        <h2>{listTitle}</h2>
        <Link className="new-request-button" to="/request/new">
          Make a new request
        </Link>
      </div>

      {filteredList.length > 0 ? (
        <ul className="request-list">
          {filteredList.map((request) => (
            <li className="request-item" key={request.id}>
              <div>
                <span>
                  <strong>
                    {request.leave_type.name}
                  </strong> · {' '}
                  ({request.decision?.status && (
                    <span className="request-status">
                      {request.decision.status}
                    </span>
                  )})
                </span>
                <span>
                  {request.start_date} to {request.end_date} ·{' '}
                  {request.total_days} days
                </span>
                <span>{request.reason}</span>
              </div>

              <Link
                className="new-request-button"
                to={`/request/${request.id}`}
              >
                View details
              </Link>
            </li>
          ))}
        </ul>
      ) : (
        <p className="empty-requests">There are no records to show.</p>
      )}
    </section>
  )
}
