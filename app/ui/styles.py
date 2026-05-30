from __future__ import annotations

from textwrap import dedent

import streamlit as st

CHAT_AVATAR_DATA = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
    "viewBox='0 0 120 120'%3E"
    "%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E"
    "%3Cstop stop-color='%23f7d9b1'/%3E"
    "%3Cstop offset='1' stop-color='%23ef7d3d'/%3E"
    "%3C/linearGradient%3E%3C/defs%3E"
    "%3Crect width='120' height='120' rx='60' fill='url(%23g)'/%3E"
    "%3Ccircle cx='60' cy='46' r='21' fill='%23fff6ea'/%3E"
    "%3Cpath d='M27 98c6-19 19-30 33-30s27 11 33 30' fill='%23fff6ea'/%3E"
    "%3Cpath d='M31 56c0-19 12-34 29-34 18 0 29 15 29 34' fill='none' "
    "stroke='%231e6a73' stroke-width='10' stroke-linecap='round'/%3E"
    "%3Crect x='18' y='56' width='14' height='24' rx='7' fill='%231e6a73'/%3E"
    "%3Crect x='88' y='56' width='14' height='24' rx='7' fill='%231e6a73'/%3E"
    "%3Ccircle cx='52' cy='46' r='3.2' fill='%231e6a73'/%3E"
    "%3Ccircle cx='68' cy='46' r='3.2' fill='%231e6a73'/%3E"
    "%3Cpath d='M52 58c4 4 12 4 16 0' fill='none' stroke='%231e6a73' "
    "stroke-width='4' stroke-linecap='round'/%3E"
    "%3Cpath d='M92 26h-7a6 6 0 0 0-6 6v5c0 3 3 6 6 6h2l6 6v-6h-1"
    " a6 6 0 0 0 6-6v-5c0-3-3-6-6-6Z' fill='%23fff6ea'/%3E"
    "%3C/svg%3E"
)


def render_html_block(html: str) -> None:
    normalized_html = dedent(html).strip()
    html_renderer = getattr(st, "html", None)
    if html_renderer is not None:
        html_renderer(normalized_html, width="stretch")
        return
    st.markdown(normalized_html, unsafe_allow_html=True)


def render_styles() -> None:
    styles = """
        <style>
        :root {
            --bg: #efe5d4;
            --ink: #201a15;
            --muted: #6d6358;
            --paper: rgba(255, 250, 244, 0.86);
            --line: rgba(94, 72, 48, 0.16);
            --accent: #bb4f1d;
            --accent-soft: #f2d0b3;
            --support: #175f68;
            --support-soft: #d6eced;
            --deep: #18323b;
            --shadow: 0 22px 64px rgba(60, 39, 23, 0.12);
            --radius-lg: 28px;
            --radius-md: 20px;
            --chat-avatar: url("__CHAT_AVATAR_DATA__");
        }

        html, body, [class*="css"] {
            font-family: "Avenir Next", "IBM Plex Sans", "Segoe UI", "Helvetica Neue", sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(242, 208, 179, 0.92), transparent 30%),
                radial-gradient(circle at top right, rgba(214, 236, 237, 0.96), transparent 28%),
                linear-gradient(180deg, #fcf7f0 0%, #efe5d4 100%);
            color: var(--ink);
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stAppViewContainer"] > .main {
            padding-top: 1.15rem;
        }

        .hero-shell {
            padding: 1.9rem 2rem;
            border: 1px solid var(--line);
            border-radius: 34px;
            background:
                linear-gradient(135deg, rgba(255, 250, 242, 0.96), rgba(249, 238, 222, 0.82)),
                linear-gradient(120deg, rgba(198, 90, 30, 0.08), rgba(30, 106, 115, 0.10));
            box-shadow: var(--shadow);
            overflow: hidden;
        }

        .hero-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.42rem 0.8rem;
            border-radius: 999px;
            background: rgba(30, 106, 115, 0.10);
            color: var(--support);
            font-size: 0.86rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            text-transform: uppercase;
        }

        .hero-title {
            margin: 0.9rem 0 0.7rem;
            font-size: clamp(2rem, 4vw, 3.4rem);
            line-height: 1.05;
            letter-spacing: -0.04em;
        }

        .hero-copy {
            max-width: 48rem;
            margin: 0;
            color: var(--muted);
            font-size: 1.04rem;
            line-height: 1.7;
        }

        .chip-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.75rem;
            margin-top: 1.25rem;
        }

        .page-shell {
            padding: 1.25rem 1.35rem;
            border-radius: 30px;
            background: rgba(255, 251, 246, 0.82);
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
        }

        .page-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 1.5rem;
            margin-bottom: 0.8rem;
        }

        .page-title {
            margin: 0.3rem 0 0.35rem;
            font-size: clamp(1.55rem, 2vw, 2.1rem);
            font-weight: 800;
            letter-spacing: -0.03em;
        }

        .page-copy {
            margin: 0;
            max-width: 48rem;
            color: var(--muted);
            line-height: 1.65;
        }

        .page-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            justify-content: flex-end;
        }

        .sidebar-shell {
            padding: 1rem 1rem 1.05rem;
            border-radius: 24px;
            background: linear-gradient(
                180deg,
                rgba(255, 251, 246, 0.98),
                rgba(245, 236, 223, 0.92)
            );
            border: 1px solid rgba(94, 72, 48, 0.14);
            box-shadow: 0 14px 36px rgba(60, 39, 23, 0.08);
            margin-bottom: 1rem;
        }

        .sidebar-title {
            margin: 0.25rem 0 0.3rem;
            font-size: 1rem;
            font-weight: 800;
        }

        .sidebar-copy {
            margin: 0;
            color: var(--muted);
            line-height: 1.55;
            font-size: 0.92rem;
        }

        .status-chip {
            padding: 0.62rem 0.92rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.75);
            border: 1px solid var(--line);
            font-size: 0.9rem;
            color: var(--ink);
        }

        .status-chip strong {
            color: var(--accent);
            font-weight: 800;
        }

        .section-heading {
            margin: 0.35rem 0 0.85rem;
            font-size: 1.2rem;
            font-weight: 800;
            letter-spacing: -0.02em;
        }

        .card-surface {
            border-radius: var(--radius-lg);
            background: var(--paper);
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
            padding: 1.2rem 1.25rem;
            backdrop-filter: blur(12px);
        }

        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button {
            border-radius: 999px;
            border: 1px solid rgba(32, 26, 21, 0.08);
            background:
                linear-gradient(
                    135deg,
                    rgba(255, 252, 248, 0.98),
                    rgba(244, 233, 220, 0.96)
                );
            color: var(--ink);
            box-shadow: 0 10px 30px rgba(60, 39, 23, 0.08);
            font-weight: 700;
            transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover {
            border-color: rgba(187, 79, 29, 0.22);
            box-shadow: 0 14px 34px rgba(60, 39, 23, 0.12);
            transform: translateY(-1px);
            color: var(--accent);
        }

        div[data-testid="stChatMessage"] {
            padding: 0.9rem 1rem;
            border-radius: 24px;
            border: 1px solid rgba(94, 72, 48, 0.14);
            box-shadow: 0 14px 32px rgba(60, 39, 23, 0.08);
            margin-bottom: 0.8rem;
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
            background:
                linear-gradient(
                    180deg,
                    rgba(255, 251, 246, 0.98),
                    rgba(244, 234, 219, 0.9)
                );
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            background: linear-gradient(135deg, rgba(29, 99, 108, 0.96), rgba(24, 50, 59, 0.98));
            border-color: rgba(23, 95, 104, 0.28);
        }

        div[data-testid="stChatMessage"] [data-testid="stChatMessageContent"] {
            color: var(--ink);
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
        [data-testid="stChatMessageContent"] {
            color: #fff8ef;
        }

        div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p:last-child {
            margin-bottom: 0;
        }

        .chat-role-label {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.22rem 0.58rem;
            border-radius: 999px;
            background: rgba(23, 95, 104, 0.1);
            color: var(--support);
            font-size: 0.72rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-bottom: 0.45rem;
        }

        .chat-role-label.user {
            background: rgba(255, 248, 239, 0.18);
            color: #fff4e6;
        }

        .feature-card {
            padding: 1.2rem 1.25rem;
            border-radius: var(--radius-md);
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.72);
            box-shadow: 0 16px 40px rgba(73, 48, 24, 0.08);
            margin-bottom: 0.95rem;
        }

        .feature-card a {
            color: var(--ink);
            text-decoration: none;
        }

        .feature-card a:hover {
            color: var(--accent);
        }

        .feature-title {
            margin: 0 0 0.5rem;
            font-size: 1.08rem;
            line-height: 1.35;
            font-weight: 800;
            letter-spacing: -0.02em;
            overflow-wrap: anywhere;
        }

        .feature-summary {
            margin: 0 0 0.8rem;
            color: var(--muted);
            font-size: 0.95rem;
            line-height: 1.6;
            display: -webkit-box;
            -webkit-line-clamp: 3;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .meta-line {
            color: var(--muted);
            font-size: 0.84rem;
        }

        .stat-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.85rem;
        }

        .stat-card {
            padding: 1rem;
            border-radius: 18px;
            background: rgba(255, 255, 255, 0.78);
            border: 1px solid var(--line);
        }

        .stat-label {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--muted);
            margin-bottom: 0.35rem;
        }

        .stat-value {
            font-size: 1.2rem;
            font-weight: 800;
            color: var(--ink);
        }

        .mini-card {
            padding: 1rem 1.05rem;
            border-radius: 18px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.78);
            min-height: 154px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 0.6rem;
            min-width: 0;
        }

        .mini-kicker {
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--support);
            font-weight: 800;
            display: block;
            max-width: 100%;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .mini-title {
            margin-top: 0.55rem;
            font-size: 1rem;
            font-weight: 800;
            line-height: 1.35;
            overflow-wrap: anywhere;
        }

        .mini-value {
            font-size: 1.45rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin: 0.35rem 0;
        }

        .mini-copy {
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.55;
        }

        .inline-note {
            margin-top: 0.85rem;
            padding: 0.85rem 1rem;
            border-radius: 18px;
            background: rgba(198, 90, 30, 0.08);
            border: 1px dashed rgba(198, 90, 30, 0.28);
            color: var(--ink);
        }

        .system-shell {
            padding: 1.2rem 1.25rem;
            border-radius: 28px;
            background:
                linear-gradient(180deg, rgba(255, 252, 247, 0.98), rgba(246, 236, 221, 0.9));
            border: 1px solid rgba(102, 84, 62, 0.18);
            box-shadow: var(--shadow);
        }

        .system-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin-top: 1rem;
        }

        .system-card {
            padding: 1rem;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.82);
        }

        .system-card.system-good {
            background: linear-gradient(
                180deg,
                rgba(217, 237, 240, 0.68),
                rgba(255, 255, 255, 0.96)
            );
            border-color: rgba(30, 106, 115, 0.18);
        }

        .system-card.system-warm {
            background: linear-gradient(
                180deg,
                rgba(243, 215, 191, 0.74),
                rgba(255, 255, 255, 0.96)
            );
            border-color: rgba(198, 90, 30, 0.18);
        }

        .system-card.system-neutral {
            background: rgba(255, 255, 255, 0.88);
        }

        .system-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--muted);
            margin-bottom: 0.35rem;
        }

        .system-value {
            font-size: 1.22rem;
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.03em;
        }

        .system-meta {
            margin-top: 0.35rem;
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.55;
        }

        .signal-grid {
            display: grid;
            gap: 0.82rem;
            margin-top: 0.9rem;
        }

        .signal-card {
            padding: 0.95rem 1rem;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.8);
        }

        .signal-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--support);
            font-weight: 800;
            margin-bottom: 0.35rem;
        }

        .signal-value {
            font-size: 1rem;
            line-height: 1.45;
            font-weight: 800;
            overflow-wrap: anywhere;
        }

        .signal-copy {
            margin: 0.38rem 0 0;
            color: var(--muted);
            line-height: 1.58;
            font-size: 0.92rem;
        }

        .health-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin-top: 0.95rem;
        }

        .health-card {
            padding: 1rem;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.82);
        }

        .health-card.health-good {
            background: linear-gradient(
                180deg,
                rgba(217, 237, 240, 0.72),
                rgba(255, 255, 255, 0.96)
            );
            border-color: rgba(30, 106, 115, 0.18);
        }

        .health-card.health-warn {
            background: linear-gradient(
                180deg,
                rgba(243, 215, 191, 0.74),
                rgba(255, 255, 255, 0.96)
            );
            border-color: rgba(198, 90, 30, 0.18);
        }

        .health-card.health-danger {
            background: linear-gradient(
                180deg,
                rgba(245, 213, 213, 0.8),
                rgba(255, 255, 255, 0.96)
            );
            border-color: rgba(152, 42, 42, 0.18);
        }

        .health-title {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--muted);
            margin-bottom: 0.35rem;
        }

        .health-value {
            font-size: 1.45rem;
            font-weight: 800;
            letter-spacing: -0.04em;
        }

        .health-copy {
            margin-top: 0.35rem;
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.55;
        }

        .attention-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.85rem;
            margin-top: 0.95rem;
        }

        .attention-card {
            padding: 1rem;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.84);
        }

        .attention-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            margin-bottom: 0.45rem;
        }

        .attention-source {
            font-size: 1rem;
            font-weight: 800;
            line-height: 1.35;
            overflow-wrap: anywhere;
        }

        .health-pill {
            display: inline-flex;
            align-items: center;
            padding: 0.35rem 0.6rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            white-space: nowrap;
        }

        .health-pill.state-healthy {
            background: rgba(30, 106, 115, 0.12);
            color: var(--support);
        }

        .health-pill.state-due,
        .health-pill.state-pending {
            background: rgba(198, 90, 30, 0.12);
            color: var(--accent);
        }

        .health-pill.state-failing {
            background: rgba(152, 42, 42, 0.14);
            color: #982a2a;
        }

        .health-pill.state-running {
            background: rgba(86, 86, 86, 0.12);
            color: #4f4a42;
        }

        .attention-meta {
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.55;
        }

        .hero-shell {
            padding: 2.2rem 2.25rem;
            border-radius: 38px;
            background:
                linear-gradient(135deg, rgba(255, 252, 247, 0.98), rgba(248, 237, 222, 0.84)),
                linear-gradient(120deg, rgba(187, 79, 29, 0.08), rgba(23, 95, 104, 0.12));
            position: relative;
        }

        .hero-shell::after {
            content: "";
            position: absolute;
            inset: auto 2rem 1.6rem auto;
            width: 9rem;
            height: 9rem;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(187, 79, 29, 0.14), transparent 66%);
            pointer-events: none;
        }

        .hero-grid {
            position: relative;
            z-index: 1;
            display: grid;
            grid-template-columns: 1.42fr 0.86fr;
            gap: 1.25rem;
            align-items: stretch;
        }

        .hero-title {
            font-size: clamp(2.25rem, 4vw, 4rem);
            line-height: 0.95;
        }

        .hero-support-card {
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 1rem;
            padding: 1.28rem;
            border-radius: 26px;
            background:
                linear-gradient(
                    180deg,
                    rgba(255, 255, 255, 0.78),
                    rgba(244, 235, 225, 0.84)
                );
            border: 1px solid rgba(102, 84, 62, 0.12);
            box-shadow: 0 18px 42px rgba(73, 48, 24, 0.1);
        }

        .hero-support-title {
            margin: 0;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--support);
            font-weight: 800;
        }

        .hero-support-copy {
            margin: 0.55rem 0 0;
            color: var(--muted);
            line-height: 1.65;
        }

        .hero-metric-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.8rem;
        }

        .hero-metric {
            padding: 0.92rem 0.95rem;
            border-radius: 18px;
            background: rgba(255, 250, 244, 0.94);
            border: 1px solid var(--line);
        }

        .hero-metric-label {
            font-size: 0.76rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--muted);
            margin-bottom: 0.32rem;
        }

        .hero-metric-value {
            font-size: 1.06rem;
            font-weight: 800;
            color: var(--ink);
        }

        .section-shell {
            padding: 1.15rem 1.2rem;
            border-radius: 28px;
            background: rgba(255, 250, 244, 0.82);
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
        }

        .mode-shell {
            padding: 1rem 1.15rem 1.05rem;
            border-radius: 24px;
            background:
                linear-gradient(
                    135deg,
                    rgba(255, 250, 244, 0.92),
                    rgba(239, 229, 212, 0.82)
                );
            border: 1px solid var(--line);
            box-shadow: 0 16px 38px rgba(60, 39, 23, 0.08);
        }

        .mode-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            gap: 1rem;
            margin-bottom: 0.75rem;
        }

        .mode-title {
            margin: 0;
            font-size: 1.15rem;
            font-weight: 800;
            letter-spacing: -0.02em;
        }

        .mode-copy {
            margin: 0.25rem 0 0;
            color: var(--muted);
            line-height: 1.55;
        }

        .mode-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.4rem 0.72rem;
            border-radius: 999px;
            background: rgba(23, 95, 104, 0.09);
            color: var(--support);
            font-size: 0.82rem;
            font-weight: 800;
            white-space: nowrap;
        }

        .quickstart-shell {
            padding: 1.2rem 1.2rem 0.2rem;
            border-radius: 28px;
            background:
                linear-gradient(
                    180deg,
                    rgba(255, 252, 248, 0.92),
                    rgba(246, 236, 223, 0.86)
                );
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
        }

        .workspace-shell {
            padding: 1.15rem 1.2rem;
            border-radius: 28px;
            background: linear-gradient(180deg, rgba(24, 50, 59, 0.96), rgba(28, 61, 72, 0.92));
            color: #f9f2e8;
            box-shadow: 0 24px 58px rgba(24, 50, 59, 0.18);
        }

        .workspace-kicker {
            font-size: 0.76rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: rgba(249, 242, 232, 0.68);
            font-weight: 700;
        }

        .workspace-title {
            margin: 0.35rem 0 0.4rem;
            font-size: 1.32rem;
            font-weight: 800;
            letter-spacing: -0.03em;
        }

        .workspace-copy {
            margin: 0;
            color: rgba(249, 242, 232, 0.78);
            line-height: 1.65;
        }

        .section-kicker {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--support);
            font-weight: 800;
            margin-bottom: 0.35rem;
        }

        .section-title {
            margin: 0;
            font-size: 1.38rem;
            line-height: 1.2;
            letter-spacing: -0.03em;
            font-weight: 800;
        }

        .section-copy {
            margin: 0.45rem 0 0;
            color: var(--muted);
            line-height: 1.64;
        }

        .news-board-shell {
            padding: 1.25rem;
        }

        .news-board-layout {
            display: grid;
            grid-template-columns: minmax(0, 1.12fr) minmax(0, 0.88fr);
            gap: 1rem;
            margin-top: 1rem;
            align-items: stretch;
        }

        .spotlight-card {
            height: 100%;
            display: flex;
            flex-direction: column;
            gap: 0.82rem;
            padding: 1.35rem;
            border-radius: 26px;
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.98), rgba(247, 236, 222, 0.92));
            border: 1px solid rgba(198, 90, 30, 0.16);
            box-shadow: 0 18px 42px rgba(73, 48, 24, 0.08);
        }

        .spotlight-label {
            display: inline-flex;
            align-items: center;
            padding: 0.38rem 0.7rem;
            border-radius: 999px;
            background: rgba(198, 90, 30, 0.1);
            color: var(--accent);
            font-size: 0.76rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }

        .spotlight-title {
            margin: 0.1rem 0 0.15rem;
            font-size: 1.55rem;
            line-height: 1.14;
            letter-spacing: -0.04em;
            font-weight: 800;
            overflow-wrap: anywhere;
        }

        .spotlight-title a {
            color: var(--ink);
            text-decoration: none;
        }

        .spotlight-title a:hover {
            color: var(--accent);
        }

        .spotlight-summary {
            margin: 0;
            color: var(--muted);
            line-height: 1.74;
            display: -webkit-box;
            -webkit-line-clamp: 4;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .spotlight-meta-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            align-items: center;
            margin-top: auto;
        }

        .spotlight-meta-pill {
            display: inline-flex;
            align-items: center;
            padding: 0.38rem 0.7rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.84);
            border: 1px solid rgba(94, 72, 48, 0.12);
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 700;
        }

        .news-stack-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.85rem;
        }

        .news-stack-card {
            height: 100%;
            display: flex;
            flex-direction: column;
            gap: 0.55rem;
            padding: 1rem 1.05rem;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.84);
            box-shadow: 0 14px 34px rgba(73, 48, 24, 0.07);
            min-width: 0;
        }

        .news-stack-title {
            margin: 0 0 0.4rem;
            font-size: 1rem;
            line-height: 1.4;
            font-weight: 800;
            overflow-wrap: anywhere;
        }

        .news-stack-title a {
            color: var(--ink);
            text-decoration: none;
        }

        .news-stack-title a:hover {
            color: var(--accent);
        }

        .command-card {
            padding: 1rem 1.05rem;
            border-radius: 20px;
            background: linear-gradient(180deg, rgba(30, 106, 115, 0.08), rgba(255, 255, 255, 0.9));
            border: 1px solid rgba(30, 106, 115, 0.12);
            box-shadow: 0 14px 34px rgba(73, 48, 24, 0.07);
            margin-bottom: 0.9rem;
        }

        .detail-shell {
            margin-bottom: 1rem;
            background: linear-gradient(
                180deg,
                rgba(255, 252, 247, 0.96),
                rgba(244, 235, 225, 0.92)
            );
        }

        .detail-summary {
            margin: 0.55rem 0 0;
            color: var(--muted);
            line-height: 1.72;
        }

        .detail-meta-grid {
            display: flex;
            flex-wrap: wrap;
            gap: 0.65rem;
            margin-top: 0.9rem;
        }

        .detail-meta-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            padding: 0.45rem 0.75rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.9);
            border: 1px solid rgba(102, 84, 62, 0.12);
            color: var(--muted);
            font-size: 0.84rem;
            line-height: 1.4;
        }

        .chat-result-card {
            padding: 0.62rem 0.72rem;
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.08);
            background: rgba(255, 255, 255, 0.05);
            margin: 0.35rem 0 0.45rem;
        }

        .chat-result-card .mini-kicker {
            font-size: 0.68rem;
            margin-bottom: 0.22rem;
        }

        .chat-result-title {
            margin: 0;
            font-size: 0.95rem;
            line-height: 1.35;
            font-weight: 800;
        }

        .chat-result-summary {
            margin: 0.25rem 0 0.35rem;
            color: var(--muted);
            font-size: 0.86rem;
            line-height: 1.45;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .command-title {
            margin: 0;
            font-size: 1rem;
            line-height: 1.35;
            font-weight: 800;
        }

        .command-copy {
            margin: 0.45rem 0 0;
            color: var(--muted);
            line-height: 1.58;
            font-size: 0.92rem;
        }

        .prompt-list {
            margin: 0.6rem 0 0;
            padding-left: 1.1rem;
            color: var(--muted);
        }

        .prompt-list li {
            margin-bottom: 0.35rem;
        }

        @keyframes chatPulse {
            0% {
                transform: scale(1);
                box-shadow: 0 24px 50px rgba(166, 69, 24, 0.35);
            }

            50% {
                transform: scale(1.03);
                box-shadow: 0 26px 58px rgba(166, 69, 24, 0.44);
            }

            100% {
                transform: scale(1);
                box-shadow: 0 24px 50px rgba(166, 69, 24, 0.35);
            }
        }

        div[data-testid="stPopover"] {
            position: fixed;
            right: 1.4rem;
            bottom: 1.4rem;
            z-index: 999991;
        }

        div[data-testid="stPopover"] button,
        div[data-testid="stPopover"] [role="button"] {
            position: relative;
            display: flex;
            align-items: center;
            justify-content: center;
            width: 5.4rem !important;
            min-width: 5.4rem !important;
            max-width: 5.4rem !important;
            height: 5.4rem !important;
            min-height: 5.4rem !important;
            max-height: 5.4rem !important;
            padding: 0 !important;
            aspect-ratio: 1 / 1;
            border-radius: 50% !important;
            border: 3px solid rgba(255, 250, 242, 0.96) !important;
            background:
                radial-gradient(circle at 28% 22%, rgba(255, 255, 255, 0.88), transparent 20%),
                linear-gradient(135deg, #cf5f22, #a34617);
            color: transparent !important;
            box-shadow: 0 24px 50px rgba(166, 69, 24, 0.35);
            font-size: 0 !important;
            animation: chatPulse 2.8s ease-in-out infinite;
            overflow: visible;
        }

        div[data-testid="stPopover"] button *,
        div[data-testid="stPopover"] [role="button"] * {
            opacity: 0;
            font-size: 0 !important;
            line-height: 0 !important;
        }

        div[data-testid="stPopover"] button::before,
        div[data-testid="stPopover"] [role="button"]::before {
            content: "";
            position: absolute;
            inset: 0.22rem;
            border-radius: 50%;
            background-image: var(--chat-avatar);
            background-size: cover;
            background-position: center;
            box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.28);
            pointer-events: none;
        }

        div[data-testid="stPopover"] button::after,
        div[data-testid="stPopover"] [role="button"]::after {
            content: "Bạn cần tìm kiếm thông tin gì trong ngày, tôi có thể giúp bạn";
            position: absolute;
            right: calc(100% + 0.95rem);
            top: 50%;
            transform: translateY(-50%);
            width: 16rem;
            padding: 0.9rem 1rem;
            border-radius: 1.2rem;
            background: rgba(255, 250, 242, 0.97);
            border: 1px solid rgba(102, 84, 62, 0.16);
            box-shadow: 0 18px 40px rgba(73, 48, 24, 0.18);
            color: var(--ink);
            font-size: 0.93rem;
            font-weight: 700;
            line-height: 1.45;
            text-align: left;
            pointer-events: none;
        }

        div[data-testid="stPopover"] button:hover,
        div[data-testid="stPopover"] [role="button"]:hover {
            background: linear-gradient(135deg, #db6d31, #b14d1c);
        }

        div[data-testid="stPopover"] button:hover::after,
        div[data-testid="stPopover"] [role="button"]:hover::after {
            background: rgba(255, 248, 238, 0.99);
        }

        [data-testid="stTabs"] button {
            border-radius: 999px;
            padding: 0.55rem 1rem;
            background: rgba(255, 255, 255, 0.78);
            border: 1px solid rgba(102, 84, 62, 0.14);
            color: var(--muted);
            font-weight: 700;
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            background: linear-gradient(135deg, rgba(198, 90, 30, 0.12), rgba(30, 106, 115, 0.12));
            color: var(--ink);
            border-color: rgba(198, 90, 30, 0.18);
        }

        div[data-testid="stDataFrame"] {
            border-radius: 22px;
            overflow: hidden;
            border: 1px solid var(--line);
            box-shadow: 0 14px 34px rgba(73, 48, 24, 0.08);
        }

        div.stDownloadButton > button {
            border-radius: 999px;
            background: linear-gradient(135deg, #cf5f22, #9f4213);
            color: white;
            border: none;
            font-weight: 700;
            padding: 0.6rem 1rem;
        }

        div.stDownloadButton > button:hover {
            background: linear-gradient(135deg, #dd6f31, #b14b17);
            color: white;
        }

        /* Lớp tinh chỉnh thị giác: trung tính, rõ ràng, ít chói. */
        :root {
            --bg: #f5f7fa;
            --ink: #1f2937;
            --muted: #667085;
            --paper: #ffffff;
            --line: #d9e1ea;
            --accent: #6d5bd0;
            --accent-soft: #f2f0ff;
            --support: #3f5fb5;
            --support-soft: #edf2ff;
            --deep: #21313c;
            --shadow: 0 14px 32px rgba(16, 24, 40, 0.08);
            --radius-lg: 18px;
            --radius-md: 14px;
        }

        * {
            letter-spacing: 0 !important;
        }

        .stApp {
            background: linear-gradient(180deg, #f8fafc 0%, #eef3f7 100%);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: #f8f9fc;
            border-right: 1px solid var(--line);
        }

        [data-testid="stAppViewContainer"] > .main .block-container {
            padding-top: 1.25rem;
            padding-bottom: 2.5rem;
        }

        .hero-shell,
        .page-shell,
        .section-shell,
        .quickstart-shell,
        .system-shell,
        .mode-shell,
        .card-surface,
        .detail-shell {
            border-radius: 20px;
            background: var(--paper);
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
        }

        .hero-shell {
            padding: 1.8rem 1.9rem;
            border-top: 4px solid var(--support);
            background:
                linear-gradient(135deg, rgba(255, 255, 255, 0.98), rgba(247, 249, 255, 0.96)),
                linear-gradient(120deg, rgba(63, 95, 181, 0.10), rgba(109, 91, 208, 0.06));
        }

        .hero-shell::after {
            display: none;
        }

        .hero-title {
            font-size: 2.65rem;
            line-height: 1.08;
            color: var(--ink);
        }

        .page-title {
            font-size: 1.75rem;
            line-height: 1.25;
            color: var(--ink);
        }

        .section-title {
            font-size: 1.35rem;
            line-height: 1.25;
            color: var(--ink);
        }

        .card-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            flex: 0 0 auto;
            width: 2.75rem;
            height: 2.75rem;
            border-radius: 14px;
            background: linear-gradient(135deg, #eef3ff, #f8faff);
            border: 1px solid #d8e1ff;
            color: var(--support);
        }

        .icon-glyph {
            position: relative;
            display: block;
            width: 1.55rem;
            height: 1.55rem;
            color: var(--support);
        }

        .icon-glyph::before,
        .icon-glyph::after {
            content: "";
            position: absolute;
            box-sizing: border-box;
        }

        .icon-newspaper {
            border: 2px solid currentColor;
            border-radius: 5px;
        }

        .icon-newspaper::before {
            left: 0.28rem;
            top: 0.34rem;
            width: 0.72rem;
            height: 0.12rem;
            background: currentColor;
            box-shadow: 0 0.38rem 0 currentColor, 0 0.76rem 0 currentColor;
        }

        .icon-newspaper::after {
            right: 0.28rem;
            top: 0.35rem;
            width: 0.26rem;
            height: 0.85rem;
            border-left: 2px solid currentColor;
        }

        .icon-coins::before {
            left: 0.18rem;
            top: 0.18rem;
            width: 1.18rem;
            height: 0.55rem;
            border: 2px solid currentColor;
            border-radius: 50%;
        }

        .icon-coins::after {
            left: 0.18rem;
            top: 0.5rem;
            width: 1.18rem;
            height: 0.8rem;
            border: 2px solid currentColor;
            border-top: 0;
            border-radius: 0 0 50% 50%;
            box-shadow: 0 0.32rem 0 -0.05rem currentColor;
        }

        .icon-weather::before {
            left: 0.14rem;
            bottom: 0.28rem;
            width: 1.28rem;
            height: 0.72rem;
            border: 2px solid currentColor;
            border-radius: 999px;
        }

        .icon-weather::after {
            left: 0.38rem;
            top: 0.22rem;
            width: 0.62rem;
            height: 0.62rem;
            border: 2px solid currentColor;
            border-radius: 50%;
            box-shadow: 0.46rem 0.16rem 0 -0.05rem #f8faff;
        }

        .icon-file {
            border: 2px solid currentColor;
            border-radius: 5px;
        }

        .icon-file::before {
            right: -0.02rem;
            top: -0.02rem;
            width: 0.46rem;
            height: 0.46rem;
            border-left: 2px solid currentColor;
            border-bottom: 2px solid currentColor;
            background: #f8faff;
        }

        .icon-file::after {
            left: 0.28rem;
            top: 0.72rem;
            width: 0.86rem;
            height: 0.12rem;
            background: currentColor;
            box-shadow: 0 0.36rem 0 currentColor;
        }

        .icon-route::before {
            left: 0.35rem;
            top: 0.38rem;
            width: 0.9rem;
            height: 0.78rem;
            border-top: 2px solid currentColor;
            border-right: 2px solid currentColor;
            border-radius: 0 0.5rem 0 0;
        }

        .icon-route::after {
            left: 0.12rem;
            bottom: 0.12rem;
            width: 0.42rem;
            height: 0.42rem;
            border: 2px solid currentColor;
            border-radius: 50%;
            box-shadow: 0.86rem -0.84rem 0 -0.02rem #f8faff, 0.86rem -0.84rem 0 0.1rem currentColor;
        }

        .icon-table {
            border: 2px solid currentColor;
            border-radius: 5px;
        }

        .icon-table::before {
            left: 0;
            right: 0;
            top: 0.48rem;
            border-top: 2px solid currentColor;
        }

        .icon-table::after {
            top: 0;
            bottom: 0;
            left: 0.48rem;
            border-left: 2px solid currentColor;
            box-shadow: 0.48rem 0 0 currentColor;
        }

        .icon-bot {
            border: 2px solid currentColor;
            border-radius: 7px;
        }

        .icon-bot::before {
            left: 0.35rem;
            top: 0.55rem;
            width: 0.16rem;
            height: 0.16rem;
            background: currentColor;
            border-radius: 50%;
            box-shadow: 0.55rem 0 0 currentColor;
        }

        .icon-bot::after {
            left: 0.43rem;
            bottom: 0.28rem;
            width: 0.52rem;
            border-top: 2px solid currentColor;
        }

        .icon-pulse::before {
            left: 0.05rem;
            top: 0.68rem;
            width: 1.45rem;
            height: 0.3rem;
            border-left: 2px solid currentColor;
            border-bottom: 2px solid currentColor;
            transform: skewX(-28deg);
        }
        }

        .hero-copy,
        .page-copy,
        .section-copy,
        .sidebar-copy,
        .mode-copy,
        .command-copy,
        .detail-summary,
        .mini-copy,
        .feature-summary,
        .system-meta,
        .attention-meta {
            color: var(--muted);
        }

        .hero-eyebrow,
        .section-kicker,
        .mini-kicker,
        .hero-support-title,
        .mode-badge {
            display: inline-flex;
            align-items: center;
            width: auto;
            max-width: 100%;
            padding: 0.28rem 0.62rem;
            border-radius: 999px;
            background: var(--support-soft);
            color: var(--support);
        }

        .hero-eyebrow,
        .mode-badge {
            border-radius: 999px;
            border: 1px solid rgba(63, 95, 181, 0.16);
        }

        .hero-support-card,
        .hero-metric,
        .feature-card,
        .mini-card,
        .stat-card,
        .system-card,
        .signal-card,
        .health-card,
        .attention-card,
        .news-stack-card,
        .spotlight-card,
        .command-card {
            border-radius: 14px;
            background: #ffffff;
            border: 1px solid var(--line);
            box-shadow: 0 8px 20px rgba(16, 24, 40, 0.06);
        }

        .hero-support-card {
            background: #ffffff;
        }

        .hero-metric {
            display: flex;
            align-items: center;
            gap: 0.85rem;
            min-height: 6.2rem;
        }

        .hero-metric-icon {
            width: 2.6rem;
            height: 2.6rem;
            border-radius: 13px;
        }

        .hero-metric-label {
            margin-bottom: 0.25rem;
        }

        .quick-action-card {
            position: relative;
            display: flex;
            flex-direction: column;
            gap: 0.72rem;
            min-height: 14rem;
            padding: 1.18rem 1.15rem;
            border-radius: 18px;
            background: #ffffff;
            border: 1px solid var(--line);
            box-shadow: 0 10px 24px rgba(16, 24, 40, 0.07);
        }

        .quick-action-card::before {
            content: "";
            position: absolute;
            inset: 0;
            border-radius: inherit;
            border-top: 4px solid var(--support);
            pointer-events: none;
        }

        .quick-action-icon {
            width: 3.35rem;
            height: 3.35rem;
            border-radius: 16px;
        }

        .quick-action-icon svg {
            width: 1.8rem;
            height: 1.8rem;
        }

        .spotlight-card {
            border-left: 4px solid var(--accent);
        }

        .system-card.system-good,
        .health-card.health-good {
            background: #f5f7ff;
            border-color: #d8e1ff;
        }

        .system-card.system-warm,
        .health-card.health-warn,
        .inline-note {
            background: #fff8ed;
            border-color: #f3d6ac;
        }

        .health-card.health-danger {
            background: #fff5f5;
            border-color: #f1c7c7;
        }

        .workspace-shell {
            border-radius: 18px;
            background: #f5f7ff;
            color: var(--ink);
            border: 1px solid #d8e1ff;
            box-shadow: 0 8px 20px rgba(16, 24, 40, 0.06);
        }

        .workspace-kicker,
        .workspace-copy {
            color: var(--muted);
        }

        .sidebar-shell {
            border-radius: 14px;
            background: #ffffff;
            border: 1px solid var(--line);
            box-shadow: 0 8px 18px rgba(16, 24, 40, 0.05);
        }

        [data-testid="stSidebar"] div.stButton > button {
            min-height: 2.85rem;
            justify-content: flex-start;
            border-radius: 12px;
            padding: 0.72rem 0.82rem;
            background: #ffffff;
        }

        [data-testid="stSidebar"] div.stButton > button:hover {
            background: var(--support-soft);
            border-color: rgba(63, 95, 181, 0.34);
        }

        [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
            background: var(--support);
            border-color: var(--support);
            color: #ffffff;
            box-shadow: 0 10px 24px rgba(63, 95, 181, 0.22);
        }

        [data-testid="stSidebar"] div.stButton > button[kind="primary"]:hover {
            background: #334c99;
            border-color: #334c99;
            color: #ffffff;
        }

        .status-chip,
        .detail-meta-pill {
            background: #f8fafc;
            border-color: var(--line);
            color: var(--muted);
        }

        .status-chip strong,
        .feature-card a:hover,
        .news-stack-title a:hover,
        .spotlight-title a:hover {
            color: var(--support);
        }

        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button,
        div.stDownloadButton > button {
            border-radius: 10px;
            border: 1px solid var(--line);
            background: #ffffff;
            color: var(--ink);
            box-shadow: none;
            font-weight: 700;
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover,
        div.stDownloadButton > button:hover {
            border-color: rgba(63, 95, 181, 0.38);
            background: #f1f4ff;
            color: var(--support);
            transform: none;
            box-shadow: 0 8px 18px rgba(16, 24, 40, 0.06);
        }

        div[data-testid="stTextInput"] input,
        div[data-testid="stTextArea"] textarea,
        div[data-baseweb="select"] > div {
            border-radius: 10px;
            border-color: var(--line);
            background: #ffffff;
        }

        div[role="radiogroup"] label {
            border-radius: 10px;
            padding: 0.38rem 0.5rem;
        }

        div[role="radiogroup"] label:hover {
            background: #eef6f6;
        }

        [data-testid="stTabs"] button {
            border-radius: 10px;
            background: #ffffff;
            border: 1px solid var(--line);
            color: var(--muted);
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            background: var(--support-soft);
            color: var(--support);
            border-color: #d8e1ff;
        }

        div[data-testid="stChatMessage"] {
            border-radius: 14px;
            border: 1px solid var(--line);
            box-shadow: 0 8px 20px rgba(16, 24, 40, 0.05);
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
            background: #ffffff;
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            background: #f2f4ff;
            border-color: #d8e1ff;
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
        [data-testid="stChatMessageContent"],
        .chat-role-label.user {
            color: var(--ink);
        }

        .chat-role-label,
        .chat-role-label.user {
            background: #f2f4ff;
            color: var(--support);
        }

        .chat-result-card {
            border-radius: 12px;
            border-color: var(--line);
            background: #f8fafc;
        }

        .health-pill.state-healthy {
            background: #eef2ff;
            color: var(--support);
        }

        .health-pill.state-due,
        .health-pill.state-pending {
            background: #fff3df;
            color: #8a4b22;
        }

        .health-pill.state-failing {
            background: #fdecec;
            color: #9b2c2c;
        }

        div[data-testid="stDataFrame"] {
            border-radius: 14px;
            border: 1px solid var(--line);
            box-shadow: 0 8px 20px rgba(16, 24, 40, 0.05);
        }

        @keyframes chatPulse {
            0%,
            50%,
            100% {
                transform: scale(1);
                box-shadow: 0 12px 28px rgba(63, 95, 181, 0.22);
            }
        }

        div[data-testid="stPopover"] button,
        div[data-testid="stPopover"] [role="button"] {
            width: 4.7rem !important;
            min-width: 4.7rem !important;
            max-width: 4.7rem !important;
            height: 4.7rem !important;
            min-height: 4.7rem !important;
            max-height: 4.7rem !important;
            border: 2px solid #ffffff !important;
            background: var(--support);
            box-shadow: 0 12px 28px rgba(63, 95, 181, 0.22);
            animation: chatPulse 3.6s ease-in-out infinite;
        }

        div[data-testid="stPopover"] button:hover,
        div[data-testid="stPopover"] [role="button"]:hover {
            background: #334c99;
        }

        div[data-testid="stPopover"] button::after,
        div[data-testid="stPopover"] [role="button"]::after {
            width: 15rem;
            border-radius: 12px;
            background: #ffffff;
            border-color: var(--line);
            box-shadow: 0 12px 28px rgba(16, 24, 40, 0.12);
            color: var(--ink);
        }

        @media (max-width: 900px) {
            .hero-shell {
                padding: 1.4rem 1.2rem;
            }

            .hero-title {
                font-size: 2.15rem;
            }

            .hero-grid {
                grid-template-columns: 1fr;
            }

            .hero-metric-grid {
                grid-template-columns: 1fr 1fr;
            }

            .health-grid {
                grid-template-columns: 1fr 1fr;
            }

            .attention-grid {
                grid-template-columns: 1fr;
            }

            .system-grid {
                grid-template-columns: 1fr 1fr;
            }

            .stat-grid {
                grid-template-columns: 1fr;
            }

            .news-board-layout,
            .news-stack-grid {
                grid-template-columns: 1fr;
            }
        }

        @media (max-width: 760px) {
            .health-grid {
                grid-template-columns: 1fr;
            }

            .system-grid {
                grid-template-columns: 1fr;
            }

            div[data-testid="stPopover"] {
                right: 1rem;
                bottom: 1rem;
            }

            div[data-testid="stPopover"] button::after,
            div[data-testid="stPopover"] [role="button"]::after {
                right: 0;
                top: auto;
                bottom: calc(100% + 0.8rem);
                transform: none;
                width: 13.5rem;
            }
        }

        /* HotNews AI redesign: lớp override cuối cùng quyết định giao diện thực tế. */
        :root {
            --bg: #f8fafc;
            --ink: #0f172a;
            --muted: #64748b;
            --paper: #ffffff;
            --line: #e2e8f0;
            --accent: #2563eb;
            --accent-soft: #eff6ff;
            --support: #2563eb;
            --support-soft: #eff6ff;
            --success: #16a34a;
            --warning: #f59e0b;
            --danger: #ef4444;
            --deep: #172554;
            --shadow: 0 8px 24px rgba(15, 23, 42, 0.04);
            --shadow-hover: 0 14px 30px rgba(15, 23, 42, 0.08);
            --radius-lg: 20px;
            --radius-md: 16px;
        }

        html,
        body,
        [class*="css"] {
            font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
        }

        .stApp {
            background: var(--bg);
            color: var(--ink);
        }

        .app-shell {
            width: 100%;
            max-width: 1480px;
            margin: 0 auto;
        }

        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid var(--line);
        }

        [data-testid="stAppViewContainer"] > .main .block-container {
            max-width: 1480px;
            padding-top: 1.2rem;
            padding-bottom: 3rem;
        }

        .hero-shell,
        .page-shell,
        .section-shell,
        .quickstart-shell,
        .system-shell,
        .mode-shell,
        .card-surface,
        .detail-shell,
        .filter-bar,
        .command-bar-shell {
            border: 1px solid var(--line);
            border-radius: var(--radius-lg);
            background: var(--paper);
            box-shadow: var(--shadow);
        }

        .hero-shell {
            padding: 1.5rem 1.65rem;
            border-top: 1px solid var(--line);
            background: linear-gradient(135deg, #ffffff 0%, #f8fbff 100%);
        }

        .hero-grid {
            display: grid;
            grid-template-columns: minmax(0, 1.4fr) minmax(17rem, 0.7fr);
            gap: 1.5rem;
            align-items: end;
            margin-top: 0.75rem;
        }

        .hero-title {
            margin: 0;
            color: var(--ink);
            font-size: clamp(2rem, 3.2vw, 3.15rem);
            line-height: 1;
            letter-spacing: -0.06em !important;
        }

        .hero-copy {
            max-width: 46rem;
            margin-top: 0.65rem;
            color: var(--muted);
            font-size: 1.04rem;
            line-height: 1.7;
        }

        .hero-runtime {
            padding: 1rem;
            border: 1px solid var(--line);
            border-radius: 16px;
            background: rgba(255, 255, 255, 0.84);
        }

        .hero-runtime-copy {
            margin: 0.7rem 0 0;
            color: var(--muted);
            font-size: 0.88rem;
            line-height: 1.5;
        }

        .page-shell {
            padding: 1.25rem 1.4rem;
        }

        .page-title {
            color: var(--ink);
            font-size: 1.7rem;
            letter-spacing: -0.035em !important;
        }

        .page-copy,
        .section-copy,
        .command-bar-copy {
            color: var(--muted);
            line-height: 1.65;
        }

        .section-shell,
        .filter-bar {
            padding: 1.15rem 1.2rem;
        }

        .section-kicker,
        .hero-eyebrow,
        .mini-kicker {
            display: inline-flex;
            align-items: center;
            width: auto;
            padding: 0.25rem 0.58rem;
            border: 1px solid #dbeafe;
            border-radius: 999px;
            background: var(--accent-soft);
            color: var(--accent);
            font-size: 0.72rem;
            font-weight: 800;
            text-transform: uppercase;
        }

        .section-title {
            margin-top: 0.45rem;
            color: var(--ink);
            font-size: 1.2rem;
            letter-spacing: -0.025em !important;
        }

        .command-bar-shell {
            padding: 1.05rem 1.2rem 0.45rem;
            background: linear-gradient(135deg, #ffffff 0%, #f8fbff 100%);
        }

        .command-bar-title {
            margin-top: 0.42rem;
            color: var(--ink);
            font-size: 1.12rem;
            font-weight: 800;
        }

        .command-bar-copy {
            margin: 0.25rem 0 0.5rem;
            font-size: 0.9rem;
        }

        .kpi-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.9rem;
        }

        .kpi-card {
            display: flex;
            align-items: center;
            gap: 0.85rem;
            min-width: 0;
            padding: 1rem;
            border: 1px solid var(--line);
            border-radius: 16px;
            background: #ffffff;
            box-shadow: var(--shadow);
            transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
        }

        .kpi-card:hover,
        .feature-card:hover,
        .mini-card:hover,
        .source-card:hover {
            border-color: #bfdbfe;
            box-shadow: var(--shadow-hover);
            transform: translateY(-2px);
        }

        .kpi-icon {
            width: 2.65rem;
            height: 2.65rem;
            border-radius: 12px;
        }

        .kpi-label {
            color: var(--muted);
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
        }

        .kpi-value {
            margin-top: 0.2rem;
            color: var(--ink);
            font-size: 1.28rem;
            font-weight: 800;
        }

        .kpi-copy {
            margin-top: 0.18rem;
            color: var(--muted);
            font-size: 0.78rem;
        }

        .briefing-grid,
        .assistant-grid {
            display: grid;
            grid-template-columns: minmax(0, 1.6fr) minmax(18rem, 0.72fr);
            gap: 1rem;
            align-items: start;
        }

        .briefing-side-panel {
            background: linear-gradient(180deg, #ffffff 0%, #f8fbff 100%);
        }

        .briefing-block {
            margin-top: 1rem;
            padding-top: 0.95rem;
            border-top: 1px solid var(--line);
        }

        .briefing-label {
            margin-bottom: 0.6rem;
            color: var(--muted);
            font-size: 0.76rem;
            font-weight: 800;
            text-transform: uppercase;
        }

        .tag-row,
        .metadata-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
        }

        .tag-pill,
        .status-pill,
        .status-chip,
        .detail-meta-pill,
        .spotlight-meta-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            padding: 0.36rem 0.62rem;
            border: 1px solid var(--line);
            border-radius: 999px;
            background: #ffffff;
            color: var(--muted);
            font-size: 0.76rem;
            font-weight: 700;
        }

        .status-chip strong {
            color: var(--accent);
        }

        .source-stack {
            display: grid;
            gap: 0.48rem;
        }

        .source-card {
            display: flex;
            justify-content: space-between;
            gap: 0.75rem;
            padding: 0.68rem 0.72rem;
            border: 1px solid var(--line);
            border-radius: 12px;
            background: #ffffff;
            color: var(--muted);
            font-size: 0.82rem;
            transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
        }

        .source-card strong {
            color: var(--accent);
            white-space: nowrap;
        }

        .feature-card,
        .mini-card,
        .spotlight-card,
        .news-stack-card,
        .quick-action-card,
        .system-card,
        .health-card,
        .attention-card,
        .signal-card,
        .chat-result-card {
            border: 1px solid var(--line);
            border-radius: 16px;
            background: #ffffff;
            box-shadow: var(--shadow);
        }

        .feature-card,
        .mini-card {
            padding: 1rem;
            transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
        }

        .spotlight-card {
            border-left: 4px solid var(--accent);
            background: #ffffff;
        }

        .spotlight-label {
            background: var(--accent-soft);
            color: var(--accent);
        }

        .spotlight-title,
        .feature-title,
        .news-stack-title,
        .mini-title {
            color: var(--ink);
        }

        .spotlight-summary,
        .feature-summary,
        .mini-copy,
        .meta-line {
            color: var(--muted);
        }

        .system-grid {
            grid-template-columns: repeat(3, minmax(0, 1fr));
        }

        .system-card.system-good,
        .health-card.health-good {
            border-color: #bbf7d0;
            background: #f0fdf4;
        }

        .system-card.system-warm,
        .health-card.health-warn {
            border-color: #fde68a;
            background: #fffbeb;
        }

        .health-card.health-danger {
            border-color: #fecaca;
            background: #fef2f2;
        }

        .filter-bar {
            margin-bottom: 0.85rem;
        }

        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button,
        div.stDownloadButton > button {
            min-height: 2.6rem;
            border: 1px solid var(--line);
            border-radius: 10px;
            background: #ffffff;
            color: var(--ink);
            box-shadow: none;
            font-weight: 700;
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover,
        div.stDownloadButton > button:hover {
            border-color: #bfdbfe;
            background: var(--accent-soft);
            color: var(--accent);
            box-shadow: 0 6px 16px rgba(37, 99, 235, 0.08);
            transform: none;
        }

        [data-testid="stSidebar"] div.stButton > button {
            border-radius: 10px;
            background: #ffffff;
            color: var(--muted);
        }

        [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
            border-color: #bfdbfe;
            background: var(--accent-soft);
            color: var(--accent);
            box-shadow: none;
        }

        [data-testid="stTabs"] button {
            border-radius: 10px;
            border-color: transparent;
            background: transparent;
            color: var(--muted);
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            border-color: #bfdbfe;
            background: var(--accent-soft);
            color: var(--accent);
        }

        div[data-testid="stChatMessage"] {
            border: 1px solid var(--line);
            border-radius: 16px;
            box-shadow: var(--shadow);
        }

        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            border-color: #dbeafe;
            background: #f8fbff;
        }

        div[data-testid="stPopover"] {
            right: 1.25rem;
            bottom: 1.25rem;
        }

        div[data-testid="stPopover"] button,
        div[data-testid="stPopover"] [role="button"] {
            width: 4rem !important;
            min-width: 4rem !important;
            max-width: 4rem !important;
            height: 4rem !important;
            min-height: 4rem !important;
            max-height: 4rem !important;
            border-color: #ffffff !important;
            background: var(--accent);
            box-shadow: 0 12px 24px rgba(37, 99, 235, 0.2);
        }

        div[data-testid="stPopover"] button:hover,
        div[data-testid="stPopover"] [role="button"]:hover {
            background: #1d4ed8;
        }

        @media (max-width: 1000px) {
            .kpi-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }

            .system-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }

        @media (max-width: 760px) {
            [data-testid="stAppViewContainer"] > .main .block-container {
                padding: 0.85rem 0.75rem 2.5rem;
            }

            .hero-grid,
            .briefing-grid,
            .assistant-grid,
            .kpi-grid,
            .system-grid {
                grid-template-columns: 1fr;
            }

            .hero-shell,
            .page-shell,
            .section-shell,
            .filter-bar,
            .command-bar-shell {
                padding: 1rem;
                border-radius: 16px;
            }

            .hero-title {
                font-size: 2.15rem;
            }

            div[data-testid="stPopover"] {
                right: 0.75rem;
                bottom: 0.75rem;
            }

            div[data-testid="stPopover"] button,
            div[data-testid="stPopover"] [role="button"] {
                width: 3.45rem !important;
                min-width: 3.45rem !important;
                max-width: 3.45rem !important;
                height: 3.45rem !important;
                min-height: 3.45rem !important;
                max-height: 3.45rem !important;
            }
        }

        /* Compact palette: ít màu hơn, giảm độ nổi để đọc nhanh hơn. */
        :root {
            --bg: #f7f8fa;
            --ink: #172033;
            --muted: #667085;
            --paper: #ffffff;
            --line: #e5e7eb;
            --accent: #0f766e;
            --accent-soft: #f0fdfa;
            --support: #0f766e;
            --support-soft: #f0fdfa;
            --deep: #134e4a;
            --shadow: 0 4px 14px rgba(15, 23, 42, 0.035);
            --shadow-hover: 0 8px 20px rgba(15, 23, 42, 0.07);
        }

        [data-testid="stAppViewContainer"] > .main .block-container {
            padding-top: 0.9rem;
        }

        .hero-shell {
            padding: 1.15rem 1.3rem;
            background: #ffffff;
        }

        .hero-title {
            font-size: clamp(1.85rem, 2.8vw, 2.6rem);
        }

        .hero-copy {
            margin-top: 0.45rem;
            font-size: 0.96rem;
        }

        .hero-runtime {
            padding: 0.78rem;
            background: #fbfcfd;
        }

        .page-shell,
        .section-shell,
        .filter-bar {
            padding: 0.95rem 1rem;
        }

        .page-title {
            font-size: 1.5rem;
        }

        .section-title {
            font-size: 1.1rem;
        }

        .section-copy,
        .page-copy {
            font-size: 0.9rem;
        }

        .kpi-grid {
            gap: 0.7rem;
        }

        .kpi-card {
            gap: 0.7rem;
            padding: 0.82rem;
        }

        .kpi-value {
            font-size: 1.12rem;
        }

        .feature-card,
        .mini-card,
        .spotlight-card,
        .news-stack-card,
        .system-card,
        .health-card,
        .attention-card,
        .signal-card {
            border-radius: 14px;
        }

        .mini-card {
            min-height: 126px;
        }

        .sidebar-shell {
            margin-bottom: 0.7rem;
            padding: 0.82rem;
            border-radius: 12px;
            box-shadow: none;
        }

        .sidebar-brand {
            color: var(--ink);
            font-size: 1.05rem;
            font-weight: 850;
            letter-spacing: -0.03em !important;
        }

        .account-card {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            padding: 0.68rem;
            border: 1px solid var(--line);
            border-radius: 12px;
            background: #ffffff;
        }

        .account-avatar {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 2rem;
            height: 2rem;
            border-radius: 50%;
            background: var(--accent-soft);
            color: var(--accent);
            font-size: 0.85rem;
            font-weight: 800;
        }

        .account-copy {
            display: grid;
            min-width: 0;
            gap: 0.08rem;
        }

        .account-copy strong,
        .account-copy span {
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .account-copy strong {
            color: var(--ink);
            font-size: 0.84rem;
        }

        .account-copy span {
            color: var(--muted);
            font-size: 0.74rem;
        }

        [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
            border-color: #ccfbf1;
            background: var(--accent-soft);
            color: var(--accent);
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            border-color: #ccfbf1;
            background: var(--accent-soft);
            color: var(--accent);
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover,
        div.stDownloadButton > button:hover {
            border-color: #99f6e4;
            background: var(--accent-soft);
            color: var(--accent);
            box-shadow: 0 4px 12px rgba(15, 118, 110, 0.08);
        }

        div[data-testid="stPopover"] button,
        div[data-testid="stPopover"] [role="button"] {
            background: var(--accent);
            box-shadow: 0 10px 20px rgba(15, 118, 110, 0.18);
        }

        div[data-testid="stPopover"] button:hover,
        div[data-testid="stPopover"] [role="button"]:hover {
            background: var(--deep);
        }

        /* Dark theme override: tăng tương phản để chữ luôn đọc rõ. */
        :root {
            --bg: #0b1120;
            --ink: #f8fafc;
            --muted: #cbd5e1;
            --paper: #111827;
            --line: #334155;
            --accent: #2dd4bf;
            --accent-soft: rgba(45, 212, 191, 0.12);
            --support: #2dd4bf;
            --support-soft: rgba(45, 212, 191, 0.12);
            --deep: #0f766e;
            --shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
            --shadow-hover: 0 12px 28px rgba(0, 0, 0, 0.28);
        }

        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stAppViewContainer"] > .main {
            background: var(--bg);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: #0f172a;
            border-right-color: var(--line);
        }

        .hero-shell,
        .page-shell,
        .section-shell,
        .quickstart-shell,
        .system-shell,
        .mode-shell,
        .card-surface,
        .detail-shell,
        .filter-bar,
        .command-bar-shell,
        .hero-runtime,
        .sidebar-shell,
        .account-card,
        .kpi-card,
        .feature-card,
        .mini-card,
        .spotlight-card,
        .news-stack-card,
        .quick-action-card,
        .system-card,
        .health-card,
        .attention-card,
        .signal-card,
        .chat-result-card,
        .source-card {
            border-color: var(--line);
            background: var(--paper);
            color: var(--ink);
        }

        .hero-shell,
        .command-bar-shell,
        .briefing-side-panel {
            background: linear-gradient(135deg, #111827 0%, #172033 100%);
        }

        .hero-title,
        .page-title,
        .section-title,
        .sidebar-brand,
        .sidebar-title,
        .mini-title,
        .mini-value,
        .feature-title,
        .spotlight-title,
        .news-stack-title,
        .kpi-value,
        .command-bar-title,
        .signal-value,
        .system-value,
        .attention-source,
        .chat-result-title,
        .account-copy strong {
            color: var(--ink);
        }

        .hero-copy,
        .page-copy,
        .section-copy,
        .sidebar-copy,
        .mini-copy,
        .feature-summary,
        .spotlight-summary,
        .meta-line,
        .signal-copy,
        .system-meta,
        .attention-meta,
        .health-copy,
        .command-bar-copy,
        .hero-runtime-copy,
        .account-copy span,
        .source-card {
            color: var(--muted);
        }

        .section-kicker,
        .hero-eyebrow,
        .mini-kicker,
        .tag-pill,
        .status-pill,
        .mode-badge {
            border-color: rgba(45, 212, 191, 0.28);
            background: var(--accent-soft);
            color: var(--accent);
        }

        .status-chip,
        .detail-meta-pill,
        .spotlight-meta-pill {
            border-color: var(--line);
            background: #172033;
            color: var(--muted);
        }

        .status-chip strong,
        .source-card strong {
            color: var(--accent);
        }

        .status-pill.status-warning {
            border-color: rgba(245, 158, 11, 0.42);
            background: rgba(245, 158, 11, 0.12);
            color: #fbbf24;
        }

        .card-icon,
        .account-avatar {
            border-color: rgba(45, 212, 191, 0.24);
            background: var(--accent-soft);
            color: var(--accent);
        }

        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button,
        div.stDownloadButton > button,
        [data-testid="stTabs"] button,
        [data-testid="stSidebar"] div.stButton > button {
            border-color: var(--line);
            background: #172033;
            color: var(--ink);
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover,
        div.stDownloadButton > button:hover,
        [data-testid="stSidebar"] div.stButton > button:hover {
            border-color: rgba(45, 212, 191, 0.52);
            background: rgba(45, 212, 191, 0.12);
            color: var(--accent);
        }

        [data-testid="stSidebar"] div.stButton > button[kind="primary"],
        [data-testid="stTabs"] button[aria-selected="true"] {
            border-color: rgba(45, 212, 191, 0.45);
            background: rgba(45, 212, 191, 0.15);
            color: var(--accent);
        }

        div[data-testid="stTextInput"] input,
        div[data-testid="stTextArea"] textarea,
        div[data-baseweb="select"] > div,
        div[data-testid="stMultiSelect"] > div,
        [data-testid="stNumberInput"] input {
            border-color: var(--line);
            background: #172033;
            color: var(--ink);
        }

        div[data-testid="stTextInput"] input::placeholder,
        div[data-testid="stTextArea"] textarea::placeholder {
            color: #94a3b8;
        }

        label,
        [data-testid="stCaptionContainer"],
        [data-testid="stMarkdownContainer"],
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li,
        [data-testid="stWidgetLabel"] {
            color: var(--ink);
        }

        div[data-testid="stChatMessage"],
        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]),
        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            border-color: var(--line);
            background: #111827;
        }

        div[data-testid="stChatMessage"] [data-testid="stChatMessageContent"],
        div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
        [data-testid="stChatMessageContent"] {
            color: var(--ink);
        }

        div[data-testid="stDataFrame"] {
            border-color: var(--line);
            background: #111827;
        }

        .system-card.system-good,
        .health-card.health-good {
            border-color: rgba(34, 197, 94, 0.36);
            background: rgba(34, 197, 94, 0.09);
        }

        .system-card.system-warm,
        .health-card.health-warn,
        .inline-note {
            border-color: rgba(245, 158, 11, 0.4);
            background: rgba(245, 158, 11, 0.1);
            color: var(--ink);
        }

        .health-card.health-danger {
            border-color: rgba(239, 68, 68, 0.4);
            background: rgba(239, 68, 68, 0.1);
        }

        details,
        [data-testid="stExpander"] {
            border-color: var(--line);
            background: #111827;
            color: var(--ink);
        }

        /* Compact overview: ưu tiên scan nhanh và dành không gian cho biểu đồ. */
        .hero-shell {
            padding: 1.15rem 1.3rem;
        }

        .hero-title {
            margin: 0.28rem 0 0;
            font-size: clamp(1.9rem, 3vw, 2.75rem);
        }

        .hero-copy {
            max-width: 46rem;
            margin: 0.4rem 0 0;
        }

        .hero-runtime {
            padding: 0.82rem;
        }

        .hero-runtime-copy {
            margin: 0.55rem 0 0;
            font-size: 0.82rem;
        }

        .command-bar-shell {
            padding: 0.9rem 1rem 0.25rem;
        }

        .kpi-card {
            padding: 0.78rem;
            box-shadow: none;
        }

        .kpi-icon {
            width: 2.2rem;
            height: 2.2rem;
        }

        .kpi-value {
            font-size: 1.05rem;
        }

        .kpi-copy {
            font-size: 0.72rem;
        }

        [data-testid="stVegaLiteChart"] {
            padding: 0.55rem;
            border: 1px solid var(--line);
            border-radius: 14px;
            background: #111827;
        }
        </style>
        """
    render_html_block(styles.replace("__CHAT_AVATAR_DATA__", CHAT_AVATAR_DATA))
