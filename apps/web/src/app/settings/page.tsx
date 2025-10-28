"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, User, Bell, Globe, Trash2 } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function SettingsPage() {
  const router = useRouter()
  const [user, setUser] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const userData = localStorage.getItem("user")
    if (userData) {
      setUser(JSON.parse(userData))
    }
    setLoading(false)
  }, [])

  const handleLogout = () => {
    localStorage.removeItem("access_token")
    localStorage.removeItem("refresh_token")
    localStorage.removeItem("user")
    router.push("/")
  }

  if (loading) {
    return <div className="flex h-screen items-center justify-center">Cargando...</div>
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

      <main className="container max-w-4xl px-4 py-8">
        <h1 className="text-3xl font-bold mb-8">Configuración</h1>

        <div className="space-y-6">
          {/* Profile */}
          <Card>
            <CardHeader>
              <div className="flex items-center gap-2">
                <User className="h-5 w-5" />
                <CardTitle>Perfil</CardTitle>
              </div>
              <CardDescription>Información de tu cuenta</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="text-sm font-medium">Nombre</label>
                <p className="text-muted-foreground">{user?.name || "N/A"}</p>
              </div>
              <div>
                <label className="text-sm font-medium">Email</label>
                <p className="text-muted-foreground">{user?.email || "N/A"}</p>
              </div>
              <div>
                <label className="text-sm font-medium">Idioma</label>
                <p className="text-muted-foreground capitalize">{user?.locale || "es"}</p>
              </div>
            </CardContent>
          </Card>

          {/* Preferences */}
          <Card>
            <CardHeader>
              <div className="flex items-center gap-2">
                <Globe className="h-5 w-5" />
                <CardTitle>Preferencias</CardTitle>
              </div>
              <CardDescription>Personaliza tu experiencia de aprendizaje</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium">Modo oscuro</div>
                  <div className="text-sm text-muted-foreground">Cambia el tema de la aplicación</div>
                </div>
                <Button variant="outline" size="sm">Próximamente</Button>
              </div>
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium">Zona horaria</div>
                  <div className="text-sm text-muted-foreground">{user?.timezone || "UTC"}</div>
                </div>
                <Button variant="outline" size="sm">Cambiar</Button>
              </div>
            </CardContent>
          </Card>

          {/* Notifications */}
          <Card>
            <CardHeader>
              <div className="flex items-center gap-2">
                <Bell className="h-5 w-5" />
                <CardTitle>Notificaciones</CardTitle>
              </div>
              <CardDescription>Gestiona cómo y cuándo recibes notificaciones</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium">Recordatorios de estudio</div>
                  <div className="text-sm text-muted-foreground">Recibe recordatorios diarios</div>
                </div>
                <Button variant="outline" size="sm">Activar</Button>
              </div>
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium">Revisiones SRS</div>
                  <div className="text-sm text-muted-foreground">Notificaciones de tarjetas por revisar</div>
                </div>
                <Button variant="outline" size="sm">Activar</Button>
              </div>
            </CardContent>
          </Card>

          {/* Account Actions */}
          <Card>
            <CardHeader>
              <CardTitle>Acciones de cuenta</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <Button onClick={handleLogout} variant="outline" className="w-full justify-start">
                Cerrar sesión
              </Button>
              <Button variant="destructive" className="w-full justify-start">
                <Trash2 className="mr-2 h-4 w-4" />
                Eliminar cuenta
              </Button>
            </CardContent>
          </Card>
        </div>
      </main>
    </div>
  )
}

