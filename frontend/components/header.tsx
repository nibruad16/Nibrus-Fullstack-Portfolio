'use client'

import { useState, useEffect } from 'react'
import Link from 'next/link'

export function Header() {
  const [activeSection, setActiveSection] = useState('about')

  const scrollToSection = (id: string) => {
    setActiveSection(id)
    const element = document.getElementById(id)
    element?.scrollIntoView({ behavior: 'smooth' })
  }

  return (
    <header className="fixed top-0 w-full bg-background/80 backdrop-blur-md border-b border-border z-50">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link href="/" className="text-2xl font-bold text-primary hover:text-accent transition-colors">
            {'<DEV />'}
          </Link>
          
          <nav className="hidden md:flex gap-8">
            {['about', 'projects', 'skills', 'contact'].map((item) => (
              <button
                key={item}
                onClick={() => scrollToSection(item)}
                className={`text-sm font-medium transition-colors capitalize ${
                  activeSection === item
                    ? 'text-accent border-b-2 border-accent pb-1'
                    : 'text-foreground/70 hover:text-foreground'
                }`}
              >
                {item}
              </button>
            ))}
          </nav>

          <Link
            href="mailto:your.email@example.com"
            className="hidden md:block px-6 py-2 bg-accent text-accent-foreground rounded-full text-sm font-medium hover:opacity-90 transition-opacity"
          >
            Get in touch
          </Link>
        </div>
      </div>
    </header>
  )
}
