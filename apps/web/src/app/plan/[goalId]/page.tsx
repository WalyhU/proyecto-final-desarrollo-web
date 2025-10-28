"use client"

import { useEffect, useState } from "react"
import { useRouter, useParams } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, BookOpen, PlayCircle, FileText, CheckCircle2, Clock, Loader2, Brain } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function PlanPage() {
  const router = useRouter()
  const params = useParams()
  const goalId = params.goalId as string
  
  const [goal, setGoal] = useState<any>(null)
  const [plan, setPlan] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [generating, setGenerating] = useState(false)
  const [error, setError] = useState("")

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch goal
        const goalResponse = await api.get(`/goals/${goalId}`)
        setGoal(goalResponse.data)

        // Try to fetch existing plan
        try {
          const planResponse = await api.get(`/planner/${goalId}`)
          setPlan(planResponse.data)
        } catch (err: any) {
          // If no plan exists, offer to generate one
          if (err.response?.status === 404) {
            setPlan(null)
          }
        }
      } catch (err: any) {
        setError(err.response?.data?.detail || "Error al cargar el plan")
      } finally {
        setLoading(false)
      }
    }

    if (goalId) {
      fetchData()
    }
  }, [goalId])

  const generatePlan = async () => {
    setGenerating(true)
    setError("")

    try {
      const response = await api.post("/planner/generate", { goal_id: parseInt(goalId) })
      setPlan(response.data)
    } catch (err: any) {
      setError(err.response?.data?.detail || "Error al generar el plan")
    } finally {
      setGenerating(false)
    }
  }

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    )
  }

  if (!goal) {
    return (
      <div className="flex h-screen flex-col items-center justify-center">
        <p className="text-lg">Meta no encontrada</p>
        <Link href="/dashboard" className="mt-4">
          <Button>Volver al dashboard</Button>
        </Link>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-background">
      <style jsx global>{`
        @media print {
          header, button { display: none !important; }
          .no-print { display: none !important; }
        }
      `}</style>
      <header className="border-b no-print">
        <div className="container flex h-16 items-center justify-between px-4">
          <Link href="/dashboard">
            <Button variant="ghost" size="sm">
              <ArrowLeft className="mr-2 h-4 w-4" />
              Dashboard
            </Button>
          </Link>
          <div className="flex items-center gap-2">
            <Button variant="outline" size="sm" onClick={() => window.print()}>
              Exportar PDF
            </Button>
          </div>
        </div>
      </header>

      <main className="container px-4 py-8">
        {/* Goal Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2">{goal.title}</h1>
          {goal.description && (
            <p className="text-lg text-muted-foreground">{goal.description}</p>
          )}
          <div className="flex items-center gap-4 mt-4 text-sm">
            <div className="flex items-center gap-1">
              <Clock className="h-4 w-4" />
              <span>{goal.weekly_hours}h/semana</span>
            </div>
            <div className="flex items-center gap-1">
              <span className="capitalize">{goal.level}</span>
            </div>
            {goal.deadline_weeks && (
              <div>
                <span>{goal.deadline_weeks} semanas</span>
              </div>
            )}
          </div>
        </div>

        {error && (
          <div className="mb-6 rounded-md bg-destructive/10 p-4 text-sm text-destructive">
            {error}
          </div>
        )}

        {/* Generate Plan Section */}
        {!plan && !generating && (
          <Card>
            <CardHeader>
              <CardTitle>Genera tu plan personalizado</CardTitle>
              <CardDescription>
                La IA creará un plan de estudios estructurado con módulos, lecciones y recursos
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Button onClick={generatePlan} size="lg">
                <Brain className="mr-2 h-5 w-5" />
                Generar plan con IA
              </Button>
            </CardContent>
          </Card>
        )}

        {generating && (
          <Card>
            <CardContent className="py-12">
              <div className="flex flex-col items-center justify-center">
                <Loader2 className="h-12 w-12 animate-spin text-primary mb-4" />
                <h3 className="text-xl font-semibold mb-2">Generando tu plan...</h3>
                <p className="text-muted-foreground">
                  Esto puede tomar 30-60 segundos mientras la IA analiza y estructura tu plan
                </p>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Plan Display */}
        {plan && (
          <div className="space-y-6">
            {/* Plan Summary */}
            <Card>
              <CardHeader>
                <CardTitle>Resumen del Plan</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="grid gap-4 md:grid-cols-3">
                  <div className="text-center p-4 bg-muted rounded-lg">
                    <div className="text-3xl font-bold text-primary">
                      {plan.modules?.length || 0}
                    </div>
                    <div className="text-sm text-muted-foreground">Módulos</div>
                  </div>
                  <div className="text-center p-4 bg-muted rounded-lg">
                    <div className="text-3xl font-bold text-primary">
                      {plan.total_weeks || goal.deadline_weeks || plan.modules?.length || 0}
                    </div>
                    <div className="text-sm text-muted-foreground">Semanas</div>
                  </div>
                  <div className="text-center p-4 bg-muted rounded-lg">
                    <div className="text-3xl font-bold text-primary">
                      {plan.total_hours || (goal.weekly_hours && goal.deadline_weeks ? goal.weekly_hours * goal.deadline_weeks : 0)}h
                    </div>
                    <div className="text-sm text-muted-foreground">Total Horas</div>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Modules */}
            <div className="space-y-4">
              <h2 className="text-2xl font-bold">Módulos y Lecciones</h2>
              
              {plan.modules && plan.modules.length > 0 ? (
                plan.modules.map((module: any, idx: number) => (
                  <Card key={module.id || idx}>
                    <CardHeader>
                      <div className="flex items-start justify-between">
                        <div>
                          <CardTitle>
                            Módulo {idx + 1}: {module.title}
                          </CardTitle>
                          {module.description && (
                            <CardDescription className="mt-2">{module.description}</CardDescription>
                          )}
                        </div>
                        {module.week_number && (
                          <div className="rounded-full bg-primary/10 px-3 py-1 text-sm font-medium">
                            Semana {module.week_number}
                          </div>
                        )}
                      </div>
                    </CardHeader>
                    <CardContent>
                      {/* Learning Outcomes */}
                      {module.outcomes && module.outcomes.length > 0 && (
                        <div className="mb-4">
                          <h4 className="text-sm font-semibold mb-2">Resultados de aprendizaje:</h4>
                          <ul className="space-y-1">
                            {module.outcomes.map((outcome: string, i: number) => (
                              <li key={i} className="flex items-start gap-2 text-sm">
                                <CheckCircle2 className="h-4 w-4 text-primary mt-0.5 flex-shrink-0" />
                                <span>{outcome}</span>
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}

                      {/* Lessons */}
                      {module.lessons && module.lessons.length > 0 && (
                        <div className="space-y-2">
                          <h4 className="text-sm font-semibold">Lecciones:</h4>
                          {module.lessons.map((lesson: any, lessonIdx: number) => (
                            <Link
                              key={lesson.id || lessonIdx}
                              href={`/lesson/${lesson.id}`}
                              className="block"
                            >
                              <div className="flex items-center justify-between p-3 rounded-lg border hover:bg-muted transition-colors">
                                <div className="flex items-center gap-3">
                                  <BookOpen className="h-5 w-5 text-primary" />
                                  <div>
                                    <div className="font-medium">{lesson.title}</div>
                                    {lesson.description && (
                                      <div className="text-sm text-muted-foreground">{lesson.description}</div>
                                    )}
                                  </div>
                                </div>
                                <div className="flex items-center gap-2 text-sm text-muted-foreground">
                                  {lesson.estimated_minutes && (
                                    <>
                                      <Clock className="h-4 w-4" />
                                      <span>{lesson.estimated_minutes} min</span>
                                    </>
                                  )}
                                </div>
                              </div>
                            </Link>
                          ))}
                        </div>
                      )}
                    </CardContent>
                  </Card>
                ))
              ) : (
                <div className="text-center py-8 text-muted-foreground">
                  <p>No hay módulos en este plan todavía</p>
                  <Button onClick={generatePlan} className="mt-4">
                    <Brain className="mr-2 h-4 w-4" />
                    Generar módulos con IA
                  </Button>
                </div>
              )}
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

