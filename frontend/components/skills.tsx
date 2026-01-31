export function Skills() {
  const skillCategories = [
    {
      category: 'Frontend',
      skills: ['React', 'Next.js', 'TypeScript', 'Tailwind CSS', 'Vue.js', 'REST APIs'],
    },
    {
      category: 'Backend',
      skills: ['Node.js', 'Express.js', 'PostgreSQL', 'MongoDB', 'GraphQL', 'APIs'],
    },
    {
      category: 'Tools & Platforms',
      skills: ['Git', 'Docker', 'AWS', 'Vercel', 'GitHub', 'CI/CD'],
    },
    {
      category: 'Design & UX',
      skills: ['Figma', 'UI/UX Principles', 'Responsive Design', 'Web Performance', 'Accessibility', 'Animation'],
    },
  ]

  return (
    <section id="skills" className="py-20 px-4 sm:px-6 lg:px-8 border-t border-border">
      <div className="max-w-6xl mx-auto">
        <div className="mb-12">
          <h2 className="text-4xl md:text-5xl font-bold text-primary mb-4">Skills & Expertise</h2>
          <p className="text-lg text-foreground/70">Technologies and tools I work with</p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {skillCategories.map((group, i) => (
            <div key={i} className="bg-card border border-border rounded-lg p-8">
              <h3 className="text-xl font-bold text-primary mb-6">{group.category}</h3>
              <div className="flex flex-wrap gap-3">
                {group.skills.map((skill, j) => (
                  <div
                    key={j}
                    className="px-4 py-2 bg-accent/10 border border-accent/30 text-accent rounded-full text-sm hover:bg-accent/20 transition-colors cursor-default"
                  >
                    {skill}
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>

        {/* Experience Timeline */}
        <div className="mt-16">
          <h3 className="text-2xl font-bold text-primary mb-8">Experience</h3>
          <div className="space-y-8">
            {[
              {
                role: 'Senior Full-Stack Developer',
                company: 'Tech Startup Inc.',
                period: '2022 - Present',
                description: 'Leading development of scalable web applications, mentoring junior developers, and architecting solutions.',
              },
              {
                role: 'Full-Stack Developer',
                company: 'Digital Agency Co.',
                period: '2020 - 2022',
                description: 'Built and maintained web applications for 30+ clients, focusing on performance and user experience.',
              },
              {
                role: 'Frontend Developer',
                company: 'Freelance',
                period: '2018 - 2020',
                description: 'Developed responsive websites and web applications for various startups and agencies.',
              },
            ].map((job, i) => (
              <div key={i} className="border-l-2 border-accent/30 pl-6 hover:border-accent/60 transition-colors">
                <h4 className="text-lg font-bold text-primary">{job.role}</h4>
                <p className="text-accent text-sm">{job.company}</p>
                <p className="text-foreground/60 text-sm mb-2">{job.period}</p>
                <p className="text-foreground/70">{job.description}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  )
}
