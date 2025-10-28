"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { goals } from "@/lib/api"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus, Target, Clock, TrendingUp, LogOut } from "lucide-react"
import Link from "next/link"

export default function DashboardPage() {
  const router = useRouter()
  const [userGoals, setUserGoals] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [user, setUser] = useState<any>(null)

  useEffect(() => {
    // Check if user is authenticated
    const token = localStorage.getItem("access_token")
    const userData = localStorage.getItem("user")
    
    if (!token || !userData) {
      router.push("/login")
      return
    }

    setUser(JSON.parse(userData))

    const fetchGoals = async () => {
      try {
        const response = await goals.list()
        setUserGoals(response.data)
      } catch (error: any) {
        console.error("Failed to fetch goals:", error)
        // If 401, redirect to login
        if (error.response?.status === 401) {
          localStorage.removeItem("access_token")
          localStorage.removeItem("refresh_token")
          localStorage.removeItem("user")
          router.push("/login")
        }
      } finally {
        setLoading(false)
      }
    }

    fetchGoals()
  }, [router])

  const handleLogout = () => {
    localStorage.removeItem("access_token")
    localStorage.removeItem("refresh_token")
    localStorage.removeItem("user")
    router.push("/")
  }

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <div className="text-lg">Cargando...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b">
        <div className="container flex h-16 items-center justify-between px-4">
          <div>
            <h1 className="text-2xl font-bold">Dashboard</h1>
            {user && <p className="text-sm text-muted-foreground">Hola, {user.name}</p>}
          </div>
          <div className="flex items-center gap-2">
            <Link href="/review">
              <Button variant="outline" size="sm">
                <Target className="mr-2 h-4 w-4" />
                Repasar
              </Button>
            </Link>
            <Link href="/settings">
              <Button variant="ghost" size="sm">
                Configuración
              </Button>
            </Link>
            <Button variant="ghost" size="sm" onClick={handleLogout}>
              <LogOut className="h-4 w-4" />
            </Button>
          </div>
        </div>
      </header>

      <main className="container px-4 py-8">
        {/* Stats Cards */}
        {userGoals.length > 0 && (
          <div className="grid gap-4 md:grid-cols-4 mb-8">
            <Card>
              <CardContent className="pt-6">
                <div className="text-2xl font-bold">{userGoals.length}</div>
                <div className="text-sm text-muted-foreground">Metas Activas</div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="pt-6">
                <div className="text-2xl font-bold">0</div>
                <div className="text-sm text-muted-foreground">Lecciones Completadas</div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="pt-6">
                <div className="text-2xl font-bold">0</div>
                <div className="text-sm text-muted-foreground">Tarjetas por Repasar</div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="pt-6">
                <div className="text-2xl font-bold">0h</div>
                <div className="text-sm text-muted-foreground">Tiempo Estudiado</div>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Goals Section */}
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-2xl font-bold">Mis Metas de Aprendizaje</h2>
          <Link href="/goals/new">
            <Button>
              <Plus className="mr-2 h-4 w-4" />
              Nueva Meta
            </Button>
          </Link>
        </div>

        {userGoals.length === 0 ? (
          <Card>
            <CardContent className="flex flex-col items-center justify-center py-20">
              <Target className="mb-4 h-16 w-16 text-muted-foreground" />
              <h2 className="mb-2 text-2xl font-semibold">
                No tienes metas de aprendizaje aún
              </h2>
              <p className="mb-8 text-muted-foreground">
                Crea tu primera meta para que la IA genere un plan personalizado
              </p>
              <Link href="/goals/new">
                <Button size="lg">
                  <Plus className="mr-2 h-5 w-5" />
                  Crear primera meta
                </Button>
              </Link>
            </CardContent>
          </Card>
        ) : (
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {userGoals.map((goal) => (
              <Link key={goal.id} href={`/plan/${goal.id}`}>
                <Card className="h-full hover:shadow-lg transition-all cursor-pointer hover:border-primary">
                  <CardHeader>
                    <CardTitle className="text-xl">{goal.title}</CardTitle>
                    {goal.description && (
                      <CardDescription className="line-clamp-2">{goal.description}</CardDescription>
                    )}
                  </CardHeader>
                  <CardContent>
                    <div className="flex items-center gap-4 text-sm text-muted-foreground mb-4">
                      <div className="flex items-center gap-1">
                        <Clock className="h-4 w-4" />
                        <span>{goal.weekly_hours}h/sem</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <TrendingUp className="h-4 w-4" />
                        <span className="capitalize">{goal.level}</span>
                      </div>
                      {goal.deadline_weeks && (
                        <div className="flex items-center gap-1">
                          <span>{goal.deadline_weeks} sem</span>
                        </div>
                      )}
                    </div>
                    <div>
                      <div className="flex items-center justify-between text-sm mb-1">
                        <span>Progreso</span>
                        <span className="font-medium">0%</span>
                      </div>
                      <div className="h-2 w-full bg-muted rounded-full overflow-hidden">
                        <div className="h-full bg-primary" style={{ width: '0%' }}></div>
                      </div>
                    </div>
                    <Button className="w-full mt-4" size="sm">
                      Ver Plan
                    </Button>
                  </CardContent>
                </Card>
              </Link>
            ))}
          </div>
        )}
      </main>
    </div>
  )
}

