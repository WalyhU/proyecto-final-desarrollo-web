"use client"

import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Brain, LogOut, Settings, BookOpen, Target, RotateCcw } from "lucide-react"
import Link from "next/link"

export function Navbar() {
  const router = useRouter()

  const handleLogout = () => {
    localStorage.removeItem("access_token")
    localStorage.removeItem("refresh_token")
    localStorage.removeItem("user")
    router.push("/")
  }

  return (
    <header className="border-b bg-background">
      <div className="container flex h-16 items-center justify-between px-4">
        <Link href="/dashboard" className="flex items-center gap-2 hover:opacity-80 transition-opacity">
          <Brain className="h-6 w-6 text-primary" />
          <span className="text-xl font-bold">Learning Assistant</span>
        </Link>

        <nav className="flex items-center gap-1">
          <Link href="/dashboard">
            <Button variant="ghost" size="sm">
              <Target className="mr-2 h-4 w-4" />
              Mis Metas
            </Button>
          </Link>
          <Link href="/review">
            <Button variant="ghost" size="sm">
              <RotateCcw className="mr-2 h-4 w-4" />
              Repasar
            </Button>
          </Link>
          <Link href="/settings">
            <Button variant="ghost" size="sm">
              <Settings className="mr-2 h-4 w-4" />
            </Button>
          </Link>
          <Button variant="ghost" size="sm" onClick={handleLogout}>
            <LogOut className="h-4 w-4" />
          </Button>
        </nav>
      </div>
    </header>
  )
}

