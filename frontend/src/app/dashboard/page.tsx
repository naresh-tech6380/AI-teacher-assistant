import Link from 'next/link'
import DashboardLayout from '@/components/layout/DashboardLayout'
import PageContainer, { PageHeader } from '@/components/ui/PageContainer'
import Card, { CardContent, CardDescription, CardTitle } from '@/components/ui/Card'
import Button from '@/components/ui/Button'

export default function DashboardPage() {
  const stats = [
    { label: 'Total Assignments', value: '0', change: '+0%', trend: 'up' },
    { label: 'Question Papers', value: '0', change: '+0%', trend: 'up' },
    { label: 'Lesson Plans', value: '0', change: '+0%', trend: 'up' },
    { label: 'Students', value: '0', change: '+0%', trend: 'up' },
  ]

  const recentActivity = [
    { title: 'Welcome to AI Teacher Assistant', time: 'Just now', type: 'welcome' },
  ]

  return (
    <DashboardLayout>
      <PageContainer>
        <PageHeader
          title="Dashboard"
          description="Welcome back! Start creating AI-powered teaching materials."
          action={
            <Link href="/assignments/new">
              <Button>
                <svg className="w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
                </svg>
                Create New
              </Button>
            </Link>
          }
        />

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {stats.map((stat, index) => (
            <Card key={index} padding="lg">
              <CardContent>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-600">{stat.label}</p>
                    <p className="text-3xl font-bold text-gray-900 mt-2">{stat.value}</p>
                  </div>
                  <div className={`text-sm font-medium ${stat.trend === 'up' ? 'text-green-600' : 'text-red-600'}`}>
                    {stat.change}
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="grid lg:grid-cols-3 gap-6 mb-8">
          <Link href="/assignments/new">
            <Card hover padding="lg" className="cursor-pointer h-full">
              <CardContent>
                <div className="w-12 h-12 bg-primary-100 rounded-xl flex items-center justify-center text-primary-600 mb-4">
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                  </svg>
                </div>
                <CardTitle>Generate Assignment</CardTitle>
                <CardDescription>Create a new assignment with AI assistance</CardDescription>
              </CardContent>
            </Card>
          </Link>

          <Link href="/question-papers/new">
            <Card hover padding="lg" className="cursor-pointer h-full">
              <CardContent>
                <div className="w-12 h-12 bg-secondary-100 rounded-xl flex items-center justify-center text-secondary-600 mb-4">
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <CardTitle>Create Question Paper</CardTitle>
                <CardDescription>Generate a comprehensive question paper</CardDescription>
              </CardContent>
            </Card>
          </Link>

          <Link href="/lesson-plans/new">
            <Card hover padding="lg" className="cursor-pointer h-full">
              <CardContent>
                <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center text-green-600 mb-4">
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                  </svg>
                </div>
                <CardTitle>Design Lesson Plan</CardTitle>
                <CardDescription>Create a detailed lesson plan</CardDescription>
              </CardContent>
            </Card>
          </Link>
        </div>

        {/* Recent Activity */}
        <Card>
          <CardContent className="p-6">
            <CardTitle className="mb-6">Recent Activity</CardTitle>
            <div className="space-y-4">
              {recentActivity.map((activity, index) => (
                <div key={index} className="flex items-center justify-between py-3 border-b border-gray-100 last:border-0">
                  <div className="flex items-center gap-4">
                    <div className="w-10 h-10 bg-primary-100 rounded-lg flex items-center justify-center">
                      <svg className="w-5 h-5 text-primary-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14.828 14.828a4 4 0 01-5.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                    <div>
                      <p className="font-medium text-gray-900">{activity.title}</p>
                      <p className="text-sm text-gray-500">{activity.time}</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </PageContainer>
    </DashboardLayout>
  )
}
