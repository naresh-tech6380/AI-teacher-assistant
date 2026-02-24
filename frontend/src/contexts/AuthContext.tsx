'use client'

import { createContext, useContext, ReactNode } from 'react'

interface User {
  id: number
  email: string
  full_name: string
  department: string
  subject_specialization: string
}

interface AuthContextType {
  user: User
  isAuthenticated: boolean
}

// Fake user data - no authentication needed
const fakeUser: User = {
  id: 1,
  email: "teacher@example.com",
  full_name: "Demo Teacher",
  department: "Science Department",
  subject_specialization: "Mathematics, Physics"
}

const AuthContext = createContext<AuthContextType>({
  user: fakeUser,
  isAuthenticated: true
})

export function AuthProvider({ children }: { children: ReactNode }) {
  // Always return fake user - no auth needed
  return (
    <AuthContext.Provider
      value={{
        user: fakeUser,
        isAuthenticated: true
      }}
    >
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  return useContext(AuthContext)
}
