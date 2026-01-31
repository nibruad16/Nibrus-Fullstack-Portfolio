export function Hero() {
  return (
    <section className="pt-32 pb-20 px-4 sm:px-6 lg:px-8">
      <div className="max-w-6xl mx-auto">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div className="space-y-8">
            <div className="space-y-4">
              <h1 className="text-6xl md:text-7xl font-bold text-primary leading-tight">
                Full-Stack Developer
              </h1>
              <p className="text-xl text-foreground/70 max-w-lg">
                Crafting exceptional digital experiences with cutting-edge full-stack development. I build scalable, performant applications that users love.
              </p>
            </div>
            
            <div className="flex flex-col sm:flex-row gap-4">
              <button className="px-8 py-3 bg-accent text-accent-foreground rounded-full font-medium hover:opacity-90 transition-opacity">
                View My Work
              </button>
              <button className="px-8 py-3 border border-foreground/20 text-foreground rounded-full font-medium hover:border-accent hover:text-accent transition-colors">
                Download Resume
              </button>
            </div>

            <div className="flex gap-4 pt-4">
              {[
                { label: 'GitHub', href: '#' },
                { label: 'LinkedIn', href: '#' },
                { label: 'Twitter', href: '#' },
              ].map((link) => (
                <a
                  key={link.label}
                  href={link.href}
                  className="w-10 h-10 rounded-full border border-foreground/20 flex items-center justify-center text-foreground/60 hover:border-accent hover:text-accent transition-colors"
                  aria-label={link.label}
                >
                  <span className="text-sm">→</span>
                </a>
              ))}
            </div>
          </div>

          <div className="hidden md:block">
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-r from-accent to-accent/50 rounded-2xl blur-3xl opacity-20"></div>
              <div className="relative bg-card border border-border rounded-2xl p-8 backdrop-blur-sm">
                <div className="space-y-4">
                  <div className="h-12 bg-accent/20 rounded-lg w-3/4"></div>
                  <div className="h-4 bg-foreground/10 rounded w-full"></div>
                  <div className="h-4 bg-foreground/10 rounded w-5/6"></div>
                  <div className="flex gap-2 pt-4">
                    {[1, 2, 3].map((i) => (
                      <div key={i} className="h-8 w-8 bg-accent/30 rounded"></div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
