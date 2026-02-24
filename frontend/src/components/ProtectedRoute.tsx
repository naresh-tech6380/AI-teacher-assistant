'use client'

import { ReactNode } from 'react'

// No authentication - all routes are public
export default function ProtectedRoute({
  children,
}: {
  children: ReactNode
}) {
  // Just render children - no auth check
  return <>{children}</>
}
