import Link from "next/link";
import { ArrowRight, Shield, Clock, Users, Zap } from "lucide-react";

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-50 to-white dark:from-gray-950 dark:to-gray-900">
      {/* Navigation */}
      <nav className="border-b bg-white/50 backdrop-blur-sm dark:bg-gray-950/50">
        <div className="container mx-auto flex h-16 items-center justify-between px-4">
          <div className="flex items-center space-x-2">
            <div className="h-8 w-8 rounded-lg bg-primary" />
            <span className="text-xl font-bold">Virtual Assistant</span>
          </div>
          <div className="flex items-center space-x-4">
            <Link
              href="/login"
              className="text-sm font-medium text-muted-foreground hover:text-foreground"
            >
              Sign In
            </Link>
            <Link
              href="/signup"
              className="rounded-lg bg-primary px-4 py-2 text-sm font-medium text-primary-foreground hover:bg-primary/90"
            >
              Get Started
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-24 text-center">
        <h1 className="text-5xl font-bold tracking-tight sm:text-6xl lg:text-7xl">
          Buy Back Your Time
        </h1>
        <p className="mx-auto mt-6 max-w-2xl text-xl text-muted-foreground">
          AI-powered lifestyle management that handles your email, calendar,
          household logistics, finances, and relationships. So you can focus on
          what matters.
        </p>
        <div className="mt-10 flex justify-center gap-4">
          <Link
            href="/signup"
            className="inline-flex items-center rounded-lg bg-primary px-6 py-3 text-lg font-medium text-primary-foreground hover:bg-primary/90"
          >
            Start Free Trial
            <ArrowRight className="ml-2 h-5 w-5" />
          </Link>
          <Link
            href="#features"
            className="inline-flex items-center rounded-lg border px-6 py-3 text-lg font-medium hover:bg-muted"
          >
            Learn More
          </Link>
        </div>
      </section>

      {/* Features Grid */}
      <section id="features" className="container mx-auto px-4 py-24">
        <h2 className="text-center text-3xl font-bold">
          Everything Your Executive Assistant Does. Automated.
        </h2>
        <div className="mt-16 grid gap-8 md:grid-cols-2 lg:grid-cols-4">
          <FeatureCard
            icon={<Clock className="h-8 w-8" />}
            title="Email Autopilot"
            description="AI filters urgent emails, auto-responds to routine messages, and extracts receipts automatically."
          />
          <FeatureCard
            icon={<Users className="h-8 w-8" />}
            title="Staff Coordination"
            description="Route tasks to your driver, housekeeper, or nanny with natural language. 'Tell the driver I'm landing early.'"
          />
          <FeatureCard
            icon={<Zap className="h-8 w-8" />}
            title="Financial Operations"
            description="Bills aggregated, categorized for taxes, and approved with one tap. Unusual charges flagged instantly."
          />
          <FeatureCard
            icon={<Shield className="h-8 w-8" />}
            title="Privacy First"
            description="Your sensitive data never reaches AI. Bank accounts, SSNs, and addresses are masked before processing."
          />
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-primary py-24">
        <div className="container mx-auto px-4 text-center">
          <h2 className="text-3xl font-bold text-primary-foreground">
            Ready to reclaim your time?
          </h2>
          <p className="mx-auto mt-4 max-w-xl text-lg text-primary-foreground/80">
            Join successful executives who save 10+ hours per week with
            AI-powered lifestyle management.
          </p>
          <Link
            href="/signup"
            className="mt-8 inline-flex items-center rounded-lg bg-white px-8 py-4 text-lg font-medium text-primary hover:bg-gray-100"
          >
            Get Started Today
            <ArrowRight className="ml-2 h-5 w-5" />
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t py-12">
        <div className="container mx-auto px-4 text-center text-sm text-muted-foreground">
          <p>&copy; 2024 AI Virtual Assistant. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
}

function FeatureCard({
  icon,
  title,
  description,
}: {
  icon: React.ReactNode;
  title: string;
  description: string;
}) {
  return (
    <div className="rounded-xl border bg-card p-6 shadow-sm">
      <div className="mb-4 inline-flex rounded-lg bg-primary/10 p-3 text-primary">
        {icon}
      </div>
      <h3 className="mb-2 text-lg font-semibold">{title}</h3>
      <p className="text-sm text-muted-foreground">{description}</p>
    </div>
  );
}
