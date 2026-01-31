export function Footer() {
  return (
    <footer className="border-t border-border py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-6xl mx-auto">
        <div className="flex flex-col md:flex-row items-center justify-between gap-6">
          <div>
            <p className="text-foreground/70">© 2024 Full-Stack Developer. All rights reserved.</p>
          </div>
          <div className="flex gap-8">
            {['GitHub', 'LinkedIn', 'Twitter'].map((social) => (
              <a key={social} href="#" className="text-foreground/70 hover:text-accent transition-colors">
                {social}
              </a>
            ))}
          </div>
        </div>
      </div>
    </footer>
  )
}
