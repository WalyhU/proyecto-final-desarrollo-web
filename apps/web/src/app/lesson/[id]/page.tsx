"use client"

import { useEffect, useState } from "react"
import { useParams, useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, PlayCircle, FileText, ExternalLink, BookOpen, Brain, Loader2, CheckCircle2 } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function LessonPage() {
  const params = useParams()
  const router = useRouter()
  const lessonId = params.id as string
  
  const [lesson, setLesson] = useState<any>(null)
  const [resources, setResources] = useState<any[]>([])
  const [summary, setSummary] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [generatingSummary, setGeneratingSummary] = useState(false)
  const [selectedResource, setSelectedResource] = useState<any>(null)

  useEffect(() => {
    const fetchLesson = async () => {
      try {
        const response = await api.get(`/lessons/${lessonId}`)
        setLesson(response.data)
        setResources(response.data.resources || [])
        
        // Try to fetch summary for first resource
        if (response.data.resources && response.data.resources.length > 0) {
          const firstResource = response.data.resources[0]
          setSelectedResource(firstResource)
          
          try {
            const summaryResponse = await api.get(`/resources/${firstResource.id}/summary`)
            setSummary(summaryResponse.data)
          } catch (err) {
            // No summary yet
          }
        }
      } catch (err: any) {
        console.error("Error loading lesson:", err)
      } finally {
        setLoading(false)
      }
    }

    if (lessonId) {
      fetchLesson()
    }
  }, [lessonId])

  const generateSummary = async (resourceId: number) => {
    setGeneratingSummary(true)
    
    try {
      const response = await api.post(`/resources/${resourceId}/summarize`)
      setSummary(response.data)
    } catch (err: any) {
      console.error("Error generating summary:", err)
    } finally {
      setGeneratingSummary(false)
    }
  }

  const markAsComplete = async () => {
    try {
      await api.post("/progress", {
        lesson_id: parseInt(lessonId),
        status: "completed",
        percent_complete: 1.0,
        minutes_spent: lesson.estimated_minutes || 30,
      })
      alert("✅ Lección marcada como completada")
      router.push("/dashboard")
    } catch (err: any) {
      console.error("Error marking complete:", err)
      alert("Error al marcar como completada: " + (err.response?.data?.detail || err.message))
    }
  }

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    )
  }

  if (!lesson) {
    return (
      <div className="flex h-screen flex-col items-center justify-center">
        <p className="text-lg">Lección no encontrada</p>
        <Link href="/dashboard" className="mt-4">
          <Button>Volver al dashboard</Button>
        </Link>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b">
        <div className="container flex h-16 items-center justify-between px-4">
          <Button variant="ghost" size="sm" onClick={() => router.back()}>
            <ArrowLeft className="mr-2 h-4 w-4" />
            Volver
          </Button>
          <Button onClick={markAsComplete}>
            <CheckCircle2 className="mr-2 h-4 w-4" />
            Marcar como completada
          </Button>
        </div>
      </header>

      <main className="container max-w-5xl px-4 py-8">
        {/* Lesson Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-4">{lesson.title}</h1>
          {lesson.description && (
            <p className="text-lg text-muted-foreground mb-4">{lesson.description}</p>
          )}
          
          {lesson.outcomes && lesson.outcomes.length > 0 && (
            <Card>
              <CardHeader>
                <CardTitle className="text-lg">Objetivos de aprendizaje</CardTitle>
              </CardHeader>
              <CardContent>
                <ul className="space-y-2">
                  {lesson.outcomes.map((outcome: string, i: number) => (
                    <li key={i} className="flex items-start gap-2">
                      <CheckCircle2 className="h-5 w-5 text-primary mt-0.5 flex-shrink-0" />
                      <span>{outcome}</span>
                    </li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}
        </div>

        {/* Resources */}
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4">Recursos de Aprendizaje</h2>
          
          {resources.length > 0 ? (
            <div className="grid gap-4 md:grid-cols-2">
              {resources.map((resource: any) => (
                <Card key={resource.id} className="hover:shadow-md transition-shadow">
                  <CardHeader>
                    <div className="flex items-start justify-between">
                      <div className="flex items-center gap-2">
                        {resource.type === "video" ? (
                          <PlayCircle className="h-5 w-5 text-primary" />
                        ) : (
                          <FileText className="h-5 w-5 text-primary" />
                        )}
                        <CardTitle className="text-lg">{resource.title}</CardTitle>
                      </div>
                    </div>
                    <CardDescription className="capitalize">
                      {resource.type} • {resource.source}
                      {resource.duration_minutes && ` • ${resource.duration_minutes} min`}
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-2">
                    <a
                      href={resource.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="block"
                    >
                      <Button variant="outline" className="w-full" size="sm">
                        <ExternalLink className="mr-2 h-4 w-4" />
                        Abrir recurso
                      </Button>
                    </a>
                    <Button
                      variant="secondary"
                      className="w-full"
                      size="sm"
                      onClick={() => {
                        setSelectedResource(resource)
                        generateSummary(resource.id)
                      }}
                      disabled={generatingSummary}
                    >
                      {generatingSummary && selectedResource?.id === resource.id ? (
                        <>
                          <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                          Generando resumen...
                        </>
                      ) : (
                        <>
                          <Brain className="mr-2 h-4 w-4" />
                          Generar resumen con IA
                        </>
                      )}
                    </Button>
                  </CardContent>
                </Card>
              ))}
            </div>
          ) : (
            <Card>
              <CardContent className="py-8 text-center text-muted-foreground">
                <BookOpen className="h-12 w-12 mx-auto mb-3 opacity-50" />
                <p>No hay recursos disponibles para esta lección</p>
              </CardContent>
            </Card>
          )}
        </div>

        {/* Summary */}
        {summary && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">Resumen del Recurso</h2>
            
            <Card>
              <CardHeader>
                <CardTitle>Resumen</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm leading-relaxed whitespace-pre-line">{summary.text}</p>
              </CardContent>
            </Card>

            {summary.key_points && summary.key_points.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle>Puntos Clave</CardTitle>
                </CardHeader>
                <CardContent>
                  <ul className="space-y-2">
                    {summary.key_points.map((point: string, i: number) => (
                      <li key={i} className="flex items-start gap-2">
                        <CheckCircle2 className="h-5 w-5 text-primary mt-0.5 flex-shrink-0" />
                        <span>{point}</span>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            )}

            {summary.glossary && Object.keys(summary.glossary).length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle>Glosario</CardTitle>
                </CardHeader>
                <CardContent>
                  <dl className="space-y-3">
                    {Object.entries(summary.glossary).map(([term, definition]: [string, any]) => (
                      <div key={term}>
                        <dt className="font-semibold text-primary">{term}</dt>
                        <dd className="text-sm text-muted-foreground mt-1">{definition}</dd>
                      </div>
                    ))}
                  </dl>
                </CardContent>
              </Card>
            )}

            {summary.examples && summary.examples.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle>Ejemplos Prácticos</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {summary.examples.map((example: string, i: number) => (
                      <div key={i} className="p-3 bg-muted rounded-lg">
                        <p className="text-sm">{example}</p>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        )}
      </main>
    </div>
  )
}

