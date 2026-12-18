export interface AuthUserSummary {
  id: string;
  username: string;
  display_name: string;
  email: string;
  role: string;
  department: string | null;
  is_active: boolean;
}

export interface AuthSession {
  access_token: string;
  token_type: string;
  expires_in: number;
  user: AuthUserSummary;
}

const AUTH_STORAGE_KEY = "clearloop_auth_session";

export function getStoredSession(): AuthSession | null {
  if (typeof window === "undefined") {
    return null;
  }
  try {
    const raw = window.localStorage.getItem(AUTH_STORAGE_KEY);
    if (!raw) {
      return null;
    }
    const parsed = JSON.parse(raw) as Partial<AuthSession>;
    if (!parsed || typeof parsed.access_token !== "string" || !parsed.user) {
      return null;
    }
    return parsed as AuthSession;
  } catch {
    return null;
  }
}

export function setStoredSession(session: AuthSession): void {
  if (typeof window === "undefined") {
    return;
  }
  window.localStorage.setItem(AUTH_STORAGE_KEY, JSON.stringify(session));
  window.dispatchEvent(new CustomEvent("clearloop-auth-changed"));
}

export function clearStoredSession(): void {
  if (typeof window === "undefined") {
    return;
  }
  window.localStorage.removeItem(AUTH_STORAGE_KEY);
  window.dispatchEvent(new CustomEvent("clearloop-auth-changed"));
}

export function getAccessToken(): string | null {
  return getStoredSession()?.access_token ?? null;
}

export function formatRoleLabel(role: string): string {
  switch (role) {
    case "admin":
      return "Admin";
    case "coordinator_nurse":
      return "Coordinator Nurse";
    case "clinic_nurse":
      return "Clinic Nurse";
    case "rad_staff":
    case "radiology_staff":
      return "Radiology Staff";
    case "physician":
      return "Physician";
    case "reviewer":
      return "Reviewer";
    default:
      return role;
  }
}
