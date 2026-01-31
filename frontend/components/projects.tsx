export function Projects() {
  const projects = [
    {
      title: 'E-Commerce Platform',
      description: 'Full-stack marketplace with real-time inventory management, payment processing, and admin dashboard.',
      tech: ['Next.js', 'TypeScript', 'PostgreSQL', 'Stripe', 'Tailwind'],
      link: '#',
      featured: true,
    },
    {
      title: 'Collaborative Design Tool',
      description: 'Real-time collaborative design application with WebSocket integration and live cursor tracking.',
      tech: ['React', 'Node.js', 'WebSocket', 'MongoDB', 'Canvas API'],
      link: '#',
      featured: true,
    },
    {
      title: 'Analytics Dashboard',
      description: 'Data visualization platform with interactive charts, real-time updates, and custom reporting.',
      tech: ['React', 'D3.js', 'Express', 'Redis', 'PostgreSQL'],
      link: '#',
      featured: false,
    },
    {
      title: 'SaaS Management System',
      description: 'Multi-tenant SaaS application with authentication, billing, and team management features.',
      tech: ['Next.js', 'Prisma', 'NextAuth', 'Stripe', 'PostgreSQL'],
      link: '#',
      featured: false,
    },
    {
      title: 'Mobile App Backend',
      description: 'Scalable REST API serving a cross-platform mobile application with 100k+ daily users.',
      tech: ['Node.js', 'Express', 'PostgreSQL', 'Redis', 'AWS'],
      link: '#',
      featured: false,
    },
    {
      title: 'Content Management System',
      description: 'Headless CMS with rich text editing, media management, and custom content types.',
      tech: ['Next.js', 'Headless UI', 'GraphQL', 'MongoDB', 'S3'],
      link: '#',
      featured: false,
    },
  ]

  return (
    <section id="projects" className="py-20 px-4 sm:px-6 lg:px-8 border-t border-border">
      <div className="max-w-6xl mx-auto">
        <div className="mb-12">
          <h2 className="text-4xl md:text-5xl font-bold text-primary mb-4">Featured Projects</h2>
          <p className="text-lg text-foreground/70">Showcasing my best work and technical expertise</p>
        </div>

        {/* Featured Projects */}
        <div className="grid md:grid-cols-2 gap-8 mb-16">
          {projects
            .filter((p) => p.featured)
            .map((project, i) => (
              <a
                key={i}
                href={project.link}
                className="group bg-card border border-border rounded-xl p-8 hover:border-accent/50 transition-all hover:bg-card/50"
              >
                <div className="space-y-4">
                  <div className="w-12 h-12 bg-accent/20 rounded-lg group-hover:bg-accent/30 transition-colors"></div>
                  <h3 className="text-2xl font-bold text-primary group-hover:text-accent transition-colors">
                    {project.title}
                  </h3>
                  <p className="text-foreground/70">{project.description}</p>
                  <div className="flex flex-wrap gap-2 pt-4">
                    {project.tech.map((tech, j) => (
                      <span
                        key={j}
                        className="px-3 py-1 bg-accent/10 border border-accent/30 text-accent text-xs rounded-full"
                      >
                        {tech}
                      </span>
                    ))}
                  </div>
                  <div className="text-accent group-hover:translate-x-2 transition-transform pt-4">→</div>
                </div>
              </a>
            ))}
        </div>

        {/* All Projects Grid */}
        <div className="grid md:grid-cols-3 gap-6">
          {projects
            .filter((p) => !p.featured)
            .map((project, i) => (
              <a
                key={i}
                href={project.link}
                className="group bg-card border border-border rounded-lg p-6 hover:border-accent/50 transition-all hover:bg-card/50"
              >
                <h3 className="text-lg font-bold text-primary group-hover:text-accent transition-colors mb-2">
                  {project.title}
                </h3>
                <p className="text-sm text-foreground/70 mb-4">{project.description}</p>
                <div className="flex flex-wrap gap-2">
                  {project.tech.map((tech, j) => (
                    <span key={j} className="text-xs text-accent/70">
                      {tech}
                      {j < project.tech.length - 1 ? ' ·' : ''}
                    </span>
                  ))}
                </div>
              </a>
            ))}
        </div>
      </div>
    </section>
  )
}
