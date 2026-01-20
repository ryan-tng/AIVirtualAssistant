import {
  Mail,
  Calendar,
  DollarSign,
  CheckSquare,
  AlertCircle,
  Clock,
  TrendingUp,
  Gift,
} from "lucide-react";

export default function CommandCenter() {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold">Good morning, Ryan</h1>
        <p className="text-muted-foreground">
          Here&apos;s your daily overview. 3 items need your attention.
        </p>
      </div>

      {/* Pending Approvals Alert */}
      <div className="rounded-lg border border-amber-200 bg-amber-50 p-4 dark:border-amber-900 dark:bg-amber-950">
        <div className="flex items-start gap-3">
          <AlertCircle className="h-5 w-5 text-amber-600" />
          <div className="flex-1">
            <h3 className="font-medium text-amber-800 dark:text-amber-200">
              3 Pending Approvals
            </h3>
            <p className="mt-1 text-sm text-amber-700 dark:text-amber-300">
              $2,400 bill payment, 2 meeting requests
            </p>
          </div>
          <a
            href="/automations/approvals"
            className="rounded-md bg-amber-600 px-3 py-1.5 text-sm font-medium text-white hover:bg-amber-700"
          >
            Review
          </a>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <StatCard
          icon={<Mail className="h-5 w-5" />}
          title="Unread Emails"
          value="12"
          subtitle="3 urgent"
          trend="-5 from yesterday"
        />
        <StatCard
          icon={<Calendar className="h-5 w-5" />}
          title="Today's Events"
          value="4"
          subtitle="Next: 10:00 AM"
          trend="Board meeting"
        />
        <StatCard
          icon={<DollarSign className="h-5 w-5" />}
          title="Bills Due This Week"
          value="$4,200"
          subtitle="3 bills"
          trend="2 auto-approved"
        />
        <StatCard
          icon={<CheckSquare className="h-5 w-5" />}
          title="Pending Tasks"
          value="7"
          subtitle="2 overdue"
          trend="3 delegated"
        />
      </div>

      {/* Main Grid */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Today's Schedule */}
        <div className="rounded-lg border bg-card p-6">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-lg font-semibold">Today&apos;s Schedule</h2>
            <a href="/calendar" className="text-sm text-primary hover:underline">
              View all
            </a>
          </div>
          <div className="space-y-3">
            <ScheduleItem
              time="10:00 AM"
              title="Board Meeting"
              location="Conference Room A"
              type="meeting"
            />
            <ScheduleItem
              time="12:30 PM"
              title="Lunch with John Smith"
              location="The Capital Grille"
              type="personal"
            />
            <ScheduleItem
              time="3:00 PM"
              title="Kids Soccer Game"
              location="Westfield Park"
              type="family"
              blocked
            />
            <ScheduleItem
              time="5:00 PM"
              title="Call with Accountant"
              location="Phone"
              type="meeting"
            />
          </div>
        </div>

        {/* Urgent Emails */}
        <div className="rounded-lg border bg-card p-6">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-lg font-semibold">Urgent Emails</h2>
            <a href="/email" className="text-sm text-primary hover:underline">
              View inbox
            </a>
          </div>
          <div className="space-y-3">
            <EmailItem
              from="Sarah Chen"
              subject="Contract Review - Urgent"
              time="9:45 AM"
              urgent
            />
            <EmailItem
              from="Board Secretary"
              subject="Documents for today's meeting"
              time="8:30 AM"
              urgent
            />
            <EmailItem
              from="Mark Johnson"
              subject="RE: Investment Opportunity"
              time="Yesterday"
            />
          </div>
        </div>

        {/* Upcoming Occasions */}
        <div className="rounded-lg border bg-card p-6">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-lg font-semibold">Upcoming Occasions</h2>
            <a href="/contacts" className="text-sm text-primary hover:underline">
              View contacts
            </a>
          </div>
          <div className="space-y-3">
            <OccasionItem
              name="John Smith"
              occasion="Birthday"
              date="In 5 days"
              suggestion="Wine from preferred vendor - $150"
            />
            <OccasionItem
              name="Sarah Chen"
              occasion="Work Anniversary"
              date="In 2 weeks"
              suggestion="Congratulations card"
            />
          </div>
        </div>

        {/* Automation Stats */}
        <div className="rounded-lg border bg-card p-6">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-lg font-semibold">Automation Today</h2>
            <a
              href="/automations"
              className="text-sm text-primary hover:underline"
            >
              View rules
            </a>
          </div>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div className="rounded-full bg-green-100 p-2 dark:bg-green-900">
                  <TrendingUp className="h-4 w-4 text-green-600 dark:text-green-400" />
                </div>
                <span className="text-sm">Auto-executed actions</span>
              </div>
              <span className="text-2xl font-bold">24</span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div className="rounded-full bg-amber-100 p-2 dark:bg-amber-900">
                  <Clock className="h-4 w-4 text-amber-600 dark:text-amber-400" />
                </div>
                <span className="text-sm">Pending approvals</span>
              </div>
              <span className="text-2xl font-bold">3</span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div className="rounded-full bg-blue-100 p-2 dark:bg-blue-900">
                  <Clock className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                </div>
                <span className="text-sm">Time saved</span>
              </div>
              <span className="text-2xl font-bold">2.5h</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function StatCard({
  icon,
  title,
  value,
  subtitle,
  trend,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
  subtitle: string;
  trend: string;
}) {
  return (
    <div className="rounded-lg border bg-card p-4">
      <div className="flex items-center gap-2 text-muted-foreground">
        {icon}
        <span className="text-sm">{title}</span>
      </div>
      <div className="mt-2 flex items-baseline gap-2">
        <span className="text-3xl font-bold">{value}</span>
        <span className="text-sm text-muted-foreground">{subtitle}</span>
      </div>
      <p className="mt-1 text-xs text-muted-foreground">{trend}</p>
    </div>
  );
}

function ScheduleItem({
  time,
  title,
  location,
  type,
  blocked,
}: {
  time: string;
  title: string;
  location: string;
  type: "meeting" | "personal" | "family";
  blocked?: boolean;
}) {
  const typeColors = {
    meeting: "bg-blue-100 text-blue-700 dark:bg-blue-900 dark:text-blue-300",
    personal: "bg-purple-100 text-purple-700 dark:bg-purple-900 dark:text-purple-300",
    family: "bg-green-100 text-green-700 dark:bg-green-900 dark:text-green-300",
  };

  return (
    <div className="flex items-start gap-3 rounded-lg p-2 hover:bg-muted">
      <span className="w-20 text-sm text-muted-foreground">{time}</span>
      <div className="flex-1">
        <div className="flex items-center gap-2">
          <span className="font-medium">{title}</span>
          {blocked && (
            <span className="rounded bg-red-100 px-1.5 py-0.5 text-xs text-red-700 dark:bg-red-900 dark:text-red-300">
              Blocked
            </span>
          )}
        </div>
        <span className="text-sm text-muted-foreground">{location}</span>
      </div>
      <span className={`rounded px-2 py-0.5 text-xs ${typeColors[type]}`}>
        {type}
      </span>
    </div>
  );
}

function EmailItem({
  from,
  subject,
  time,
  urgent,
}: {
  from: string;
  subject: string;
  time: string;
  urgent?: boolean;
}) {
  return (
    <div className="flex items-start gap-3 rounded-lg p-2 hover:bg-muted">
      <div className="h-10 w-10 rounded-full bg-primary/10" />
      <div className="flex-1 min-w-0">
        <div className="flex items-center gap-2">
          <span className="font-medium truncate">{from}</span>
          {urgent && (
            <span className="rounded bg-red-100 px-1.5 py-0.5 text-xs text-red-700 dark:bg-red-900 dark:text-red-300">
              Urgent
            </span>
          )}
        </div>
        <span className="text-sm text-muted-foreground truncate block">
          {subject}
        </span>
      </div>
      <span className="text-xs text-muted-foreground whitespace-nowrap">
        {time}
      </span>
    </div>
  );
}

function OccasionItem({
  name,
  occasion,
  date,
  suggestion,
}: {
  name: string;
  occasion: string;
  date: string;
  suggestion: string;
}) {
  return (
    <div className="flex items-start gap-3 rounded-lg border p-3">
      <div className="rounded-full bg-pink-100 p-2 dark:bg-pink-900">
        <Gift className="h-4 w-4 text-pink-600 dark:text-pink-400" />
      </div>
      <div className="flex-1">
        <div className="flex items-center justify-between">
          <span className="font-medium">{name}</span>
          <span className="text-xs text-muted-foreground">{date}</span>
        </div>
        <span className="text-sm text-muted-foreground">{occasion}</span>
        <p className="mt-1 text-xs text-primary">{suggestion}</p>
      </div>
    </div>
  );
}
