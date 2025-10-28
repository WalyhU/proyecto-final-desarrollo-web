"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, Target, Loader2 } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function NewGoalPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")
  
  const [formData, setFormData] = useState({
    title: "",
    description: "",
    level: "intermediate",
    weekly_hours: 5,
    deadline_weeks: 12,
    domain: "",
  })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError("")
    setLoading(true)

    try {
      const response = await api.post("/goals", formData)
      const goalId = response.data.id
      
      // Redirect to plan generation
      router.push(`/plan/${goalId}`)
    } catch (err: any) {
      setError(err.response?.data?.detail || "Error al crear la meta")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b">
        <div className="container flex h-16 items-center px-4">
          <Link href="/dashboard">
            <Button variant="ghost" size="sm">
              <ArrowLeft className="mr-2 h-4 w-4" />
              Volver
            </Button>
          </Link>
        </div>
      </header>

      <main className="container max-w-2xl px-4 py-8">
        <div className="mb-8">
          <div className="flex items-center gap-3 mb-2">
            <Target className="h-8 w-8 text-primary" />
            <h1 className="text-3xl font-bold">Nueva Meta de Aprendizaje</h1>
          </div>
          <p className="text-muted-foreground">
            Define qué quieres aprender y la IA generará un plan personalizado
          </p>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Información de tu meta</CardTitle>
            <CardDescription>
              Completa los detalles para generar tu plan de estudios
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-6">
              {error && (
                <div className="rounded-md bg-destructive/10 p-3 text-sm text-destructive">
                  {error}
                </div>
              )}

              <div className="space-y-2">
                <label htmlFor="title" className="text-sm font-medium">
                  ¿Qué quieres aprender? *
                </label>
                <input
                  id="title"
                  type="text"
                  placeholder="Ej: Python para análisis de datos"
                  className="w-full rounded-md border px-3 py-2"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  required
                  disabled={loading}
                />
              </div>

              <div className="space-y-2">
                <label htmlFor="description" className="text-sm font-medium">
                  Descripción (opcional)
                </label>
                <textarea
                  id="description"
                  placeholder="Describe con más detalle tu objetivo, prerrequisitos o enfoque deseado"
                  className="w-full rounded-md border px-3 py-2 min-h-[100px]"
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                  disabled={loading}
                />
              </div>

              <div className="space-y-2">
                <label htmlFor="domain" className="text-sm font-medium">
                  Área o dominio
                </label>
                <input
                  id="domain"
                  type="text"
                  placeholder="Ej: Programación, Ciencia de datos, Diseño web"
                  className="w-full rounded-md border px-3 py-2"
                  value={formData.domain}
                  onChange={(e) => setFormData({ ...formData, domain: e.target.value })}
                  disabled={loading}
                />
              </div>

              <div className="grid gap-4 md:grid-cols-2">
                <div className="space-y-2">
                  <label htmlFor="level" className="text-sm font-medium">
                    Nivel actual *
                  </label>
                  <select
                    id="level"
                    className="w-full rounded-md border px-3 py-2"
                    value={formData.level}
                    onChange={(e) => setFormData({ ...formData, level: e.target.value })}
                    required
                    disabled={loading}
                  >
                    <option value="beginner">Principiante</option>
                    <option value="intermediate">Intermedio</option>
                    <option value="advanced">Avanzado</option>
                  </select>
                </div>

                <div className="space-y-2">
                  <label htmlFor="weekly_hours" className="text-sm font-medium">
                    Horas por semana *
                  </label>
                  <input
                    id="weekly_hours"
                    type="number"
                    min="1"
                    max="40"
                    className="w-full rounded-md border px-3 py-2"
                    value={formData.weekly_hours}
                    onChange={(e) => setFormData({ ...formData, weekly_hours: parseInt(e.target.value) })}
                    required
                    disabled={loading}
                  />
                </div>
              </div>

              <div className="space-y-2">
                <label htmlFor="deadline_weeks" className="text-sm font-medium">
                  Plazo en semanas *
                </label>
                <input
                  id="deadline_weeks"
                  type="number"
                  min="1"
                  max="52"
                  className="w-full rounded-md border px-3 py-2"
                  value={formData.deadline_weeks}
                  onChange={(e) => setFormData({ ...formData, deadline_weeks: parseInt(e.target.value) })}
                  required
                  disabled={loading}
                />
                <p className="text-xs text-muted-foreground">
                  Total estimado: {formData.weekly_hours * formData.deadline_weeks} horas de estudio
                </p>
              </div>

              <div className="flex gap-3 pt-4">
                <Link href="/dashboard" className="flex-1">
                  <Button type="button" variant="outline" className="w-full" disabled={loading}>
                    Cancelar
                  </Button>
                </Link>
                <Button type="submit" className="flex-1" disabled={loading}>
                  {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
                  {loading ? "Creando..." : "Crear meta y generar plan"}
                </Button>
              </div>
            </form>
          </CardContent>
        </Card>
      </main>
    </div>
  )
}

