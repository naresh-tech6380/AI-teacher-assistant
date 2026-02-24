import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Get token from cookies if needed
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized - redirect to login
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// Auth API
export const authApi = {
  login: (email: string, password: string) =>
    api.post('/api/auth/login', { email, password }),
  
  register: (userData: {
    full_name: string
    email: string
    password: string
    department: string
    subject_specialization: string
  }) => api.post('/api/auth/register', userData),
}

// AI Tools API
export const aiApi = {
  generateAssignment: (data: {
    subject: string
    grade: string
    topic: string
    difficulty: string
    duration: number
    requirements?: string
  }) => api.post('/api/ai/generate-assignment', data),
  
  generateExam: (data: {
    subject: string
    grade: string
    topics: string
    exam_type: string
    duration: number
    total_marks: number
    question_types?: string
  }) => api.post('/api/ai/generate-exam', data),
  
  generateLessonPlan: (data: {
    subject: string
    grade: string
    topic: string
    duration: number
    objectives?: string
  }) => api.post('/api/ai/generate-lesson-plan', data),
  
  checkHealth: () => api.get('/api/ai/health'),
}

// Assignments API
export const assignmentsApi = {
  getAll: () => api.get('/api/assignments'),
  getById: (id: number) => api.get(`/api/assignments/${id}`),
  create: (data: {
    title: string
    subject: string
    topic: string
    assignment_type: string
    difficulty_level: string
    content: string
    instructions?: string
    estimated_time_minutes: number
  }) => api.post('/api/assignments/generate', data),
  delete: (id: number) => api.delete(`/api/assignments/${id}`),
}

// Question Papers API
export const questionPapersApi = {
  getAll: () => api.get('/api/question-papers'),
  getById: (id: number) => api.get(`/api/question-papers/${id}`),
  create: (data: {
    title: string
    subject: string
    exam_type: string
    duration_minutes: number
    total_marks: number
    questions: any[]
    instructions?: string
    topics_covered: string[]
  }) => api.post('/api/question-papers/generate', data),
}

export default api
