import { Navigate, Route, Routes } from 'react-router-dom'
import { LoginPage } from './pages/LoginPage.jsx'
import { RegisterPage, } from './pages/RegisterPage.jsx'
import { DashboardPage } from './pages/DashboardPage.jsx'
import { NewRequestPage } from './pages/NewRequestPage.jsx'
import { AppLayout } from './components/layout/AppLayout.jsx'
import { RequestDetailPage } from './pages/RequestDetailPage.jsx'
import './App.css'

function App() {

  return (
    <Routes>
      <Route path="/" element={<Navigate to="/login" replace />} />

      <Route element={<AppLayout />}>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/request/new" element={<NewRequestPage />} />
        <Route path="/request/:requestId" element={<RequestDetailPage />} />
      </Route>

      <Route path="*" element={<Navigate to="/login" replace />} />
    </Routes>
  )
}

export default App
