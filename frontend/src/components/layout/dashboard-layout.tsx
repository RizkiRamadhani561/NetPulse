"use client";

import React, { useState, useEffect } from "react";
import Link from "next/link";
import { Icon } from "@/components/ui/icons";

interface SidebarItemProps {
  href: string;
  icon: string;
  label: string;
  active?: boolean;
  count?: number;
}

interface SidebarProps {
  children: React.ReactNode;
}

export function Sidebar({ children }: SidebarProps) {
  return <aside className="np-sidebar">{children}</aside>;
}

Sidebar.Item = function SidebarItem({ href, icon: IconName, label, active, count }: SidebarItemProps) {
  return (
    <Link
      href={href as never}
      className={`np-nav__link ${active ? "np-nav__link--active" : ""}`}
      aria-current={active ? "page" : undefined}
    >
      <Icon name={IconName} className="np-nav__icon" aria-hidden="true" />
      <span>{label}</span>
      {count !== undefined && <span className="np-nav__count">{count}</span>}
    </Link>
  );
}

interface DashboardLayoutProps {
  sidebar: React.ReactNode;
  children: React.ReactNode;
}

export function DashboardLayout({ sidebar, children }: DashboardLayoutProps) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [theme, setTheme] = useState<"dark" | "light">("dark");

  useEffect(() => {
    const saved = localStorage.getItem("theme") as "dark" | "light" | null;
    if (saved) {
      setTheme(saved);
      document.documentElement.dataset.theme = saved;
    } else if (window.matchMedia("(prefers-color-scheme: dark)").matches) {
      setTheme("dark");
      document.documentElement.dataset.theme = "dark";
    }
  }, []);

  const toggleTheme = () => {
    const next = theme === "dark" ? "light" : "dark";
    setTheme(next);
    document.documentElement.dataset.theme = next;
    localStorage.setItem("theme", next);
  };

  return (
    <div className="np-app">
      <button
        className="np-btn np-btn--secondary np-btn--icon np-mobile-menu"
        type="button"
        onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
        aria-label={mobileMenuOpen ? "Close navigation" : "Open navigation"}
        aria-expanded={mobileMenuOpen}
        aria-controls="np-sidebar"
      >
        <Icon name="i-menu" aria-hidden="true" />
      </button>

      <aside className="np-sidebar" id="np-sidebar" aria-label="Main navigation" data-mobile-open={mobileMenuOpen}>
        {sidebar}
        <div className="np-sidebar__bottom">
          <section className="np-service-card" aria-label="Monitoring service capacity">
            <div className="np-service-card__head">
              <p className="np-service-card__title">Monitoring coverage</p>
              <span className="np-badge np-badge--success">Good</span>
            </div>
            <p className="np-service-card__caption">92 of 128 nodes reporting within the last 60 seconds.</p>
            <div className="np-service-card__meter" role="progressbar" aria-label="Nodes reporting" aria-valuenow={72} aria-valuemin={0} aria-valuemax={100}>
              <span style={{ width: "72%" }}></span>
            </div>
          </section>
          <div className="np-sidebar__footer">
            <div className="np-avatar" aria-hidden="true">MR</div>
            <div className="np-user">
              <p className="np-user__name">M. Rizki Ramadhani</p>
              <p className="np-user__role">Operations admin</p>
            </div>
            <button className="np-btn np-btn--quiet np-btn--icon np-btn--sm" aria-label="Open account menu">
              <Icon name="i-chevron" aria-hidden="true" />
            </button>
          </div>
        </div>
      </aside>

      {mobileMenuOpen && (
        <div className="np-sidebar-overlay" onClick={() => setMobileMenuOpen(false)} aria-hidden="true" />
      )}

      <main className="np-main" id="overview">
        <header className="np-topbar">
          <div className="np-topbar__left">
            <div className="np-breadcrumb">
              <span>Workspace</span>
              <span aria-hidden="true">/</span>
              <strong>Overview</strong>
            </div>
          </div>
          <div className="np-topbar__actions">
            <label className="np-search">
              <Icon name="i-search" className="np-icon-sm" aria-hidden="true" />
              <span className="np-sr-only">Search</span>
              <input type="search" placeholder="Search devices, alerts…" aria-label="Search devices and alerts" />
              <kbd className="np-kbd">⌘ K</kbd>
            </label>
            <span className="np-topbar__divider" aria-hidden="true"></span>
            <button className="np-btn np-btn--secondary np-btn--icon" type="button" onClick={toggleTheme} aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} theme`} title="Toggle light / dark theme">
              <Icon name="i-theme" aria-hidden="true" />
            </button>
            <button className="np-btn np-btn--secondary np-btn--icon" type="button" aria-label="Notifications">
              <Icon name="i-bell" aria-hidden="true" />
            </button>
          </div>
        </header>

        <div className="np-page">{children}</div>
      </main>
    </div>
  );
}
