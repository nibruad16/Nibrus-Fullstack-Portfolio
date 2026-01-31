export function About() {
  return (
    <section id="about" className="py-20 px-4 sm:px-6 lg:px-8 border-t border-border">
      <div className="max-w-6xl mx-auto">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div className="space-y-6">
            <h2 className="text-4xl md:text-5xl font-bold text-primary">About Me</h2>
            <p className="text-lg text-foreground/70 leading-relaxed">
              I'm a passionate full-stack developer with 5+ years of experience building web applications. I specialize in modern JavaScript/TypeScript, React, and Node.js, with a focus on creating clean, maintainable code and exceptional user experiences.
            </p>
            <p className="text-lg text-foreground/70 leading-relaxed">
              My journey started with frontend development, but I've grown to love the entire stack. I enjoy solving complex problems, optimizing performance, and collaborating with talented teams to bring ideas to life.
            </p>
            <div className="pt-4">
              <h3 className="text-sm font-semibold text-accent uppercase tracking-wider mb-4">Currently</h3>
              <p className="text-foreground/80">Building scalable web applications at a fast-paced startup. Previously worked at design agencies and digital studios.</p>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-6">
            {[
              { number: '50+', label: 'Projects Completed' },
              { number: '30+', label: 'Happy Clients' },
              { number: '5+', label: 'Years Experience' },
              { number: '10+', label: 'Team Members' },
            ].map((stat, i) => (
              <div key={i} className="bg-card border border-border rounded-lg p-6 hover:border-accent/50 transition-colors">
                <p className="text-3xl font-bold text-accent mb-2">{stat.number}</p>
                <p className="text-sm text-foreground/70">{stat.label}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  )
}
