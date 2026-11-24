'use client';

import { FormEvent, useState } from 'react';
import { useRouter } from 'next/navigation';
import styles from './login.module.css';

type LoginError = { error?: { message?: string } };

export default function LoginPage() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const router = useRouter();

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError('');
    setLoading(true);

    try {
      const response = await fetch('/api/v1/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password, remember_me: rememberMe }),
      });

      if (!response.ok) {
        const payload = (await response.json().catch(() => null)) as LoginError | null;
        setError(payload?.error?.message ?? 'Login failed. Check your username and password.');
        return;
      }

      if (rememberMe) {
        const expiryDate = new Date();
        expiryDate.setDate(expiryDate.getDate() + 30);
        localStorage.setItem('rememberMe_expiry', expiryDate.toISOString());
        localStorage.setItem('rememberMe_username', username);
      } else {
        localStorage.removeItem('rememberMe_expiry');
        localStorage.removeItem('rememberMe_username');
      }

      router.push('/');
    } catch {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className={styles.container}>
      <section className={styles.card} aria-labelledby="login-title">
        <div className={styles.header}>
          <h1 id="login-title" className={styles.title}>NetPulse</h1>
          <p className={styles.subtitle}>Network Monitoring Dashboard</p>
        </div>

        {error ? (
          <div className={`alert alert-danger ${styles.alert}`} role="alert" aria-live="polite">
            <div>
              <div className={styles.alertHeader}>Login Failed</div>
              <div className={styles.alertMessage}>{error}</div>
            </div>
          </div>
        ) : null}

        <form onSubmit={handleSubmit} className={styles.form} noValidate>
          <div className={styles.formGroup}>
            <label htmlFor="username" className="label">Username</label>
            <input
              id="username"
              name="username"
              type="text"
              value={username}
              onChange={(event) => setUsername(event.target.value)}
              placeholder="admin"
              autoComplete="username"
              spellCheck={false}
              className="input"
              required
              disabled={loading}
            />
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="password" className="label">Password</label>
            <div className={styles.passwordWrapper}>
              <input
                id="password"
                name="password"
                type={showPassword ? 'text' : 'password'}
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                placeholder="Enter your password…"
                autoComplete="current-password"
                className={`input ${styles.passwordInput}`}
                required
                disabled={loading}
              />
              <button
                type="button"
                onClick={() => setShowPassword((visible) => !visible)}
                className={styles.toggleBtn}
                disabled={loading}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
                aria-pressed={showPassword}
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>
          </div>

          <div className={styles.rememberMe}>
            <input
              id="rememberMe"
              name="remember_me"
              type="checkbox"
              checked={rememberMe}
              onChange={(event) => setRememberMe(event.target.checked)}
              disabled={loading}
              className={styles.checkbox}
            />
            <label htmlFor="rememberMe" className={styles.checkboxLabel}>Remember me for 30 days</label>
          </div>

          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Signing in…' : 'Sign In'}
          </button>
        </form>

        <div className={styles.footer}>
          <p className={styles.footerText}>
            Don&apos;t have an account? <a href="/auth/register" className={styles.footerLink}>Sign up here</a>
          </p>
        </div>
      </section>
    </main>
  );
}
