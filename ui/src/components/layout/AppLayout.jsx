import { Outlet } from 'react-router-dom'
import { HeaderLayout } from './HeaderLayout'

export function AppLayout() {
    return (
        <div className="app-layout">
            <HeaderLayout />

            <main className="page-content">
                <Outlet />
            </main>

            <footer className="app-footer">LMA Copyright © 2026</footer>
        </div>
    )
}