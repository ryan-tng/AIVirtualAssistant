import axios from "axios";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export const api = axios.create({
  baseURL: API_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  // Get token from session/localStorage
  const token = typeof window !== "undefined" ? localStorage.getItem("token") : null;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// API functions
export const emailApi = {
  list: (params?: { folder?: string; urgency?: string }) =>
    api.get("/api/email", { params }),
  get: (id: string) => api.get(`/api/email/${id}`),
  sync: () => api.post("/api/email/sync"),
  reply: (id: string, data: { body: string }) =>
    api.post(`/api/email/${id}/reply`, data),
  archive: (id: string) => api.post(`/api/email/${id}/archive`),
};

export const calendarApi = {
  events: (params?: { start_date?: string; end_date?: string }) =>
    api.get("/api/calendar/events", { params }),
  createEvent: (data: any) => api.post("/api/calendar/events", data),
  availability: (date: string, duration: number) =>
    api.get("/api/calendar/availability", { params: { date, duration_minutes: duration } }),
  sync: () => api.post("/api/calendar/sync"),
};

export const tasksApi = {
  list: (params?: { status?: string; priority?: string }) =>
    api.get("/api/tasks", { params }),
  create: (data: any) => api.post("/api/tasks", data),
  update: (id: string, data: any) => api.put(`/api/tasks/${id}`, data),
  complete: (id: string) => api.post(`/api/tasks/${id}/complete`),
  delegate: (id: string, staffId: string) =>
    api.post(`/api/tasks/${id}/delegate`, { staff_id: staffId }),
};

export const householdApi = {
  assets: {
    list: (type?: string) => api.get("/api/household/assets", { params: { asset_type: type } }),
    get: (id: string) => api.get(`/api/household/assets/${id}`),
    create: (data: any) => api.post("/api/household/assets", data),
  },
  staff: {
    list: () => api.get("/api/household/staff"),
    get: (id: string) => api.get(`/api/household/staff/${id}`),
    message: (id: string, message: string, urgent?: boolean) =>
      api.post(`/api/household/staff/${id}/message`, { message, urgent }),
  },
  maintenance: {
    upcoming: (days?: number) =>
      api.get("/api/household/maintenance/upcoming", { params: { days } }),
  },
};

export const financeApi = {
  bills: {
    list: (status?: string) => api.get("/api/finance/bills", { params: { status } }),
    approve: (id: string) => api.post(`/api/finance/bills/${id}/approve`),
    pay: (id: string) => api.post(`/api/finance/bills/${id}/pay`),
    dueSoon: (days?: number) =>
      api.get("/api/finance/bills/due-soon", { params: { days } }),
  },
  expenses: {
    list: (params?: { category?: string; start_date?: string; end_date?: string }) =>
      api.get("/api/finance/expenses", { params }),
  },
  anomalies: () => api.get("/api/finance/anomalies"),
};

export const contactsApi = {
  list: (params?: { category?: string; search?: string }) =>
    api.get("/api/contacts", { params }),
  get: (id: string) => api.get(`/api/contacts/${id}`),
  create: (data: any) => api.post("/api/contacts", data),
  update: (id: string, data: any) => api.put(`/api/contacts/${id}`, data),
  gifts: (id: string) => api.get(`/api/contacts/${id}/gifts`),
  upcomingOccasions: (days?: number) =>
    api.get("/api/contacts/upcoming-occasions", { params: { days } }),
};

export const automationsApi = {
  rules: {
    list: () => api.get("/api/automations/rules"),
    create: (data: any) => api.post("/api/automations/rules", data),
    toggle: (id: string, enabled: boolean) =>
      api.post(`/api/automations/rules/${id}/toggle`, { enabled }),
  },
  approvals: {
    list: () => api.get("/api/automations/approvals"),
    approve: (id: string) => api.post(`/api/automations/approvals/${id}/approve`),
    reject: (id: string) => api.post(`/api/automations/approvals/${id}/reject`),
    bulkApprove: (ids: string[]) =>
      api.post("/api/automations/approvals/bulk-approve", { approval_ids: ids }),
  },
  stats: () => api.get("/api/automations/stats"),
};

export const chatApi = {
  send: (message: string, conversationId?: string) =>
    api.post("/api/chat/message", { message, conversation_id: conversationId }),
  conversations: () => api.get("/api/chat/conversations"),
  suggestions: () => api.get("/api/chat/suggestions"),
  dailyBriefing: () => api.get("/api/chat/daily-briefing"),
};
