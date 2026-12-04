(function () {
    "use strict";

    const payloadEl = document.getElementById("app-payload");
    if (!payloadEl) return;
    const DATA = JSON.parse(payloadEl.textContent);

    const SESSION_KEY = "non_tab_session_v2";
    let isInternalNav = false;

    function escapeHtml(str) {
        return String(str)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;");
    }

    function formatInlineCode(str) {
        let escaped = escapeHtml(str);
        escaped = escaped.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
        escaped = escaped.replace(/`([^`]+)`/g, "<code>$1</code>");
        return escaped;
    }

    function getCsrfToken() {
        const match = document.cookie.match(/(?:^|; )csrftoken=([^;]+)/);
        if (match) return decodeURIComponent(match[1]);
        const input = document.querySelector('input[name="csrfmiddlewaretoken"]');
        return input ? input.value : "";
    }

    /* ============================================================
       Tab-Session State (Cleared when tab/site closes)
       ============================================================ */
    function loadTabSession() {
        let raw = {};
        try {
            raw = JSON.parse(sessionStorage.getItem(SESSION_KEY) || "{}");
        } catch (e) {
            raw = {};
        }

        const savedTimer = raw.timer || {};
        let restoredSec =
            typeof savedTimer.seconds === "number" ? savedTimer.seconds : 25 * 60;
        let restoredRunning = Boolean(savedTimer.running);
        const mode = savedTimer.mode || "countdown";
        const durationSec =
            typeof savedTimer.durationSec === "number" ? savedTimer.durationSec : 25 * 60;

        if (restoredRunning && typeof savedTimer.lastTickAt === "number") {
            const elapsed = Math.max(0, Math.floor((Date.now() - savedTimer.lastTickAt) / 1000));
            if (mode === "countdown") {
                restoredSec = Math.max(0, restoredSec - elapsed);
                if (restoredSec === 0) restoredRunning = false;
            } else {
                restoredSec += elapsed;
            }
        }

        return {
            theme: raw.theme || "midnight",
            studiedTopicIds: new Set(raw.studiedTopicIds || []),
            quizResults: new Map(raw.quizResults || []),
            bookmarkedResourceIds: new Set(raw.bookmarkedResourceIds || []),
            notes: raw.notes || "",
            timer: {
                enabled: Boolean(savedTimer.enabled),
                running: restoredRunning,
                mode,
                durationSec,
                seconds: restoredSec,
                label: savedTimer.label || "FOCUS",
                intervalId: null,
            },
        };
    }

    const session = loadTabSession();
    const timer = session.timer;

    function persistTabSession() {
        try {
            sessionStorage.setItem(
                SESSION_KEY,
                JSON.stringify({
                    theme: session.theme,
                    studiedTopicIds: Array.from(session.studiedTopicIds),
                    quizResults: Array.from(session.quizResults.entries()),
                    bookmarkedResourceIds: Array.from(session.bookmarkedResourceIds),
                    notes: session.notes,
                    timer: {
                        enabled: timer.enabled,
                        running: timer.running,
                        mode: timer.mode,
                        durationSec: timer.durationSec,
                        seconds: timer.seconds,
                        label: timer.label,
                        lastTickAt: Date.now(),
                    },
                })
            );
        } catch (e) {}
    }

    /* ============================================================
       Internal Navigation vs Leave/Close Site Warning
       ============================================================ */
    document.addEventListener("click", (e) => {
        const link = e.target.closest("a.internal-nav");
        if (!link) return;
        isInternalNav = true;
        persistTabSession();
        setTimeout(() => {
            isInternalNav = false;
        }, 1200);
    });

    window.addEventListener("beforeunload", (event) => {
        if (isInternalNav) return;
        event.preventDefault();
        event.returnValue =
            "Your current session study progress, quiz scores, timer, and notes will not be saved if you leave or close this site.";
        return event.returnValue;
    });

    /* ============================================================
       Theme / Appearance Switcher (Midnight / Light / Sepia)
       ============================================================ */
    function applyTheme(theme) {
        session.theme = theme;
        document.documentElement.setAttribute("data-theme", theme);
        document.querySelectorAll("[data-set-theme]").forEach((b) => {
            b.classList.toggle("active", b.dataset.setTheme === theme);
        });
        persistTabSession();
    }

    applyTheme(session.theme);
    document.querySelectorAll("[data-set-theme]").forEach((btn) => {
        btn.addEventListener("click", () => applyTheme(btn.dataset.setTheme));
    });

    /* ============================================================
       Shared Session Counters & UI Sync
       ============================================================ */
    function updateSessionUI() {
        const studied = session.studiedTopicIds.size;
        const quizzes = session.quizResults.size;
        const bookmarks = session.bookmarkedResourceIds.size;

        const navSessionCount = document.getElementById("navSessionCount");
        if (navSessionCount) navSessionCount.textContent = String(studied);

        const quizDoneEl = document.getElementById("quizSessionCompleted");
        if (quizDoneEl) {
            const label =
                quizzes === 1
                    ? "Topic Quiz Completed This Session"
                    : "Topic Quizzes Completed This Session";
            quizDoneEl.parentElement.innerHTML = `<span id="quizSessionCompleted">${quizzes}</span> ${label}`;
        }

        const bmCount = document.getElementById("bookmarkCount");
        if (bmCount) bmCount.textContent = String(bookmarks);

        const sdTopics = document.getElementById("sdTopicsCount");
        const sdQuizzes = document.getElementById("sdQuizzesCount");
        const sdBookmarks = document.getElementById("sdBookmarksCount");
        if (sdTopics) sdTopics.textContent = String(studied);
        if (sdQuizzes) sdQuizzes.textContent = String(quizzes);
        if (sdBookmarks) sdBookmarks.textContent = String(bookmarks);

        (DATA.languages || []).forEach((lang) => {
            const el = document.querySelector(`[data-lang-progress="${lang.slug}"]`);
            if (!el) return;
            const done = lang.topics.filter((t) => session.studiedTopicIds.has(t.id)).length;
            el.textContent = `${done} / ${lang.topics.length} studied`;
        });

        document.querySelectorAll("[data-topic-pill-id]").forEach((pill) => {
            const tid = Number(pill.dataset.topicPillId);
            pill.classList.toggle("is-done", session.studiedTopicIds.has(tid));
        });

        if (DATA.page === "language_detail" && DATA.language) {
            const totalTopics = DATA.language.topics.length;
            const doneHere = DATA.language.topics.filter((t) =>
                session.studiedTopicIds.has(t.id)
            ).length;
            const pct = totalTopics ? Math.round((doneHere / totalTopics) * 100) : 0;
            const pText = document.getElementById("langPageProgressText");
            const pFill = document.getElementById("langPageProgressFill");
            if (pText) pText.textContent = `${doneHere} / ${totalTopics} Topics Studied`;
            if (pFill) pFill.style.width = `${pct}%`;
        }
    }

    function getLanguage(slug) {
        return (DATA.languages || []).find((l) => l.slug === slug) || (DATA.languages || [])[0];
    }

    /* ============================================================
       UI State
       ============================================================ */
    const defaultLang =
        DATA.page === "language_detail" && DATA.language
            ? DATA.language
            : (DATA.languages || [])[0];

    const ui = {
        activeLangSlug: defaultLang ? defaultLang.slug : "",
        activeTopicSlug:
            DATA.initial_topic_slug ||
            (defaultLang && defaultLang.topics[0] ? defaultLang.topics[0].slug : ""),
        quizLangSlug: defaultLang ? defaultLang.slug : "",
        quizTopicSlug:
            DATA.initial_topic_slug ||
            (defaultLang && defaultLang.topics[0] ? defaultLang.topics[0].slug : ""),
        quizQuestionIdx: 0,
        quizAnswers: [],
        quizCompleted: false,
        resourceDomain: "all",
        resourceCategory: "all",
        resourceQuery: "",
        featuredOnly: false,
        bookmarkedOnly: false,
    };

    /* ============================================================
       Per-Language Page: Visual Map & Lesson Reader
       ============================================================ */
    function renderVisualLearningMap() {
        const grid = document.getElementById("visualMapGrid");
        if (!grid || !DATA.language) return;
        const lang = DATA.language;

        grid.innerHTML = lang.topics
            .map((t) => {
                const isStudied = session.studiedTopicIds.has(t.id);
                const isCurrent = t.slug === ui.activeTopicSlug;
                const qRes = session.quizResults.get(t.id);
                return `
                    <button type="button" class="map-node-card ${isCurrent ? "is-current" : ""} ${isStudied ? "is-studied" : ""}" data-map-topic="${escapeHtml(t.slug)}">
                        <div class="map-node-top">
                            <span class="map-step-badge">Step ${t.order}</span>
                            <span style="font-weight:700;color:${isStudied ? "var(--accent)" : "var(--text-muted)"};">
                                ${isStudied ? "\u2713 Studied" : `${t.duration_minutes} min`}
                            </span>
                        </div>
                        <h3>${escapeHtml(t.title)}</h3>
                        <p>${formatInlineCode(t.summary)}</p>
                        <div class="map-node-foot">
                            <span>${t.questions.length} Quiz Qs${qRes ? ` • ${qRes.score}/${qRes.total}` : ""}</span>
                            <span style="color:var(--accent);font-weight:600;">Open &rarr;</span>
                        </div>
                    </button>
                `;
            })
            .join("");
    }

    function renderStudyWorkspace() {
        if (DATA.page !== "language_detail" || !DATA.language) return;
        const lang = DATA.language;
        const topic = lang.topics.find((t) => t.slug === ui.activeTopicSlug) || lang.topics[0];
        if (!topic) return;
        ui.activeTopicSlug = topic.slug;

        const topicListEl = document.getElementById("topicList");
        if (topicListEl) {
            topicListEl.innerHTML = lang.topics
                .map((t) => {
                    const isActive = t.slug === topic.slug;
                    const isDone = session.studiedTopicIds.has(t.id);
                    return `
                        <button type="button" class="topic-nav-btn ${isActive ? "active" : ""}" data-select-topic="${escapeHtml(t.slug)}">
                            <span>
                                <span class="topic-nav-title">${t.order}. ${escapeHtml(t.title)}</span>
                                <span class="topic-nav-meta">${t.duration_minutes} min &bull; ${t.questions.length} Quiz Qs</span>
                            </span>
                            ${isDone ? `<span class="topic-done-pill">\u2713</span>` : ""}
                        </button>
                    `;
                })
                .join("");
        }

        const isStudied = session.studiedTopicIds.has(topic.id);
        const topicIndex = lang.topics.findIndex((t) => t.slug === topic.slug);
        const nextTopic = lang.topics[topicIndex + 1] || null;

        const paragraphsHtml = topic.explanation
            .split(/\n\n+/)
            .map((p) => `<p>${formatInlineCode(p)}</p>`)
            .join("");

        const keyPointsHtml = (topic.key_points || [])
            .map((pt) => `<li>${formatInlineCode(pt)}</li>`)
            .join("");

        const lessonPane = document.getElementById("lessonPane");
        if (!lessonPane) return;

        lessonPane.innerHTML = `
            <div class="lesson-header">
                <div>
                    <span class="eyebrow">${escapeHtml(lang.name)} &bull; Step ${topic.order} &bull; ${topic.duration_minutes} min read</span>
                    <h3>${escapeHtml(topic.title)}</h3>
                </div>
                <button type="button" class="btn btn-sm ${isStudied ? "btn-primary" : "btn-secondary"}" id="toggleStudiedBtn">
                    ${isStudied ? "\u2713 Studied in Session" : "Mark Topic Studied"}
                </button>
            </div>

            <p class="lesson-summary">${formatInlineCode(topic.summary)}</p>
            <div class="lesson-prose">${paragraphsHtml}</div>

            <div class="keypoints-box">
                <h4>Key Takeaways</h4>
                <ul class="keypoints-list">${keyPointsHtml}</ul>
            </div>

            <div class="code-card">
                <div class="code-card-head">
                    <span>${escapeHtml(lang.name)} Example</span>
                    <button type="button" class="btn btn-sm btn-ghost" id="copyLessonCodeBtn">Copy Code</button>
                </div>
                <pre class="code-block"><code>${escapeHtml(topic.code_example)}</code></pre>
                ${topic.code_output ? `<div class="code-output">Output:\n${escapeHtml(topic.code_output)}</div>` : ""}
            </div>

            <div class="lesson-footer">
                <button type="button" class="btn btn-primary" id="takeThisTopicQuizBtn">
                    Test Yourself: "${escapeHtml(topic.title)}" Quiz (${topic.questions.length} Qs) &darr;
                </button>
                ${
                    nextTopic
                        ? `<button type="button" class="btn btn-secondary" id="nextTopicBtn">Next: ${escapeHtml(nextTopic.title)} &rarr;</button>`
                        : `<span style="font-size:0.85rem;color:var(--accent);font-weight:600;">Final topic in ${escapeHtml(lang.name)}!</span>`
                }
            </div>
        `;

        document.getElementById("toggleStudiedBtn")?.addEventListener("click", () => {
            if (session.studiedTopicIds.has(topic.id)) {
                session.studiedTopicIds.delete(topic.id);
            } else {
                session.studiedTopicIds.add(topic.id);
            }
            persistTabSession();
            updateSessionUI();
            renderVisualLearningMap();
            renderStudyWorkspace();
        });

        document.getElementById("copyLessonCodeBtn")?.addEventListener("click", (e) => {
            const btn = e.currentTarget;
            if (navigator.clipboard) {
                navigator.clipboard
                    .writeText(topic.code_example)
                    .then(() => {
                        btn.textContent = "Copied!";
                        setTimeout(() => {
                            btn.textContent = "Copy Code";
                        }, 1200);
                    })
                    .catch(() => {});
            }
        });

        document.getElementById("takeThisTopicQuizBtn")?.addEventListener("click", () => {
            startTopicQuiz(lang.slug, topic.slug);
            document.getElementById("topic-quiz")?.scrollIntoView({ behavior: "smooth" });
        });

        if (nextTopic) {
            document.getElementById("nextTopicBtn")?.addEventListener("click", () => {
                ui.activeTopicSlug = nextTopic.slug;
                renderVisualLearningMap();
                renderStudyWorkspace();
                startTopicQuiz(lang.slug, nextTopic.slug);
            });
        }
    }

    document.getElementById("visualMapGrid")?.addEventListener("click", (e) => {
        const card = e.target.closest("[data-map-topic]");
        if (!card) return;
        ui.activeTopicSlug = card.dataset.mapTopic;
        renderVisualLearningMap();
        renderStudyWorkspace();
        startTopicQuiz(ui.activeLangSlug, ui.activeTopicSlug);
        document.getElementById("lesson-reader")?.scrollIntoView({ behavior: "smooth" });
    });

    document.getElementById("topicList")?.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-select-topic]");
        if (!btn) return;
        ui.activeTopicSlug = btn.dataset.selectTopic;
        renderVisualLearningMap();
        renderStudyWorkspace();
        startTopicQuiz(ui.activeLangSlug, ui.activeTopicSlug);
    });

    /* ============================================================
       Topic-Wise Quiz Engine (Works on both Home & Language Page)
       ============================================================ */
    const quizLangSelect = document.getElementById("quizLangSelect");
    const quizTopicSelect = document.getElementById("quizTopicSelect");
    const openQuizLangPageBtn = document.getElementById("openQuizLangPageBtn");

    function populateQuizTopicDropdown(langSlug, selectedTopicSlug) {
        const lang = getLanguage(langSlug);
        if (!lang || !quizTopicSelect) return;
        quizTopicSelect.innerHTML = lang.topics
            .map(
                (t) =>
                    `<option value="${escapeHtml(t.slug)}">${t.order}. ${escapeHtml(t.title)} (${t.questions.length} Qs)</option>`
            )
            .join("");

        const chosen =
            (selectedTopicSlug && lang.topics.find((t) => t.slug === selectedTopicSlug)) ||
            lang.topics[0];
        if (chosen) {
            quizTopicSelect.value = chosen.slug;
            ui.quizTopicSlug = chosen.slug;
        }
        if (openQuizLangPageBtn && chosen) {
            openQuizLangPageBtn.href = `/learn/${lang.slug}/?topic=${encodeURIComponent(chosen.slug)}`;
        }
    }

    function startTopicQuiz(langSlug, topicSlug) {
        const lang = getLanguage(langSlug);
        if (!lang) return;
        ui.quizLangSlug = lang.slug;
        if (quizLangSelect) quizLangSelect.value = lang.slug;
        populateQuizTopicDropdown(lang.slug, topicSlug);
        ui.quizQuestionIdx = 0;
        ui.quizAnswers = [];
        ui.quizCompleted = false;
        renderQuiz();
    }

    function renderQuiz() {
        const shell = document.getElementById("quizShell");
        if (!shell) return;
        const lang = getLanguage(ui.quizLangSlug);
        if (!lang) return;
        const topic = lang.topics.find((t) => t.slug === ui.quizTopicSlug) || lang.topics[0];
        if (!topic || !topic.questions.length) return;

        const total = topic.questions.length;

        if (ui.quizCompleted) {
            const score = ui.quizAnswers.filter((a) => a.selectedIdx === a.correctIdx).length;
            const pct = Math.round((score / total) * 100);
            session.quizResults.set(topic.id, {
                topicTitle: topic.title,
                langName: lang.name,
                score,
                total,
            });
            persistTabSession();
            updateSessionUI();
            renderVisualLearningMap();
            renderQuizHistory();

            const topicIdx = lang.topics.findIndex((t) => t.slug === topic.slug);
            const nextTopic = lang.topics[topicIdx + 1] || null;
            const verdict =
                pct === 100
                    ? "Perfect score! You nailed this topic."
                    : pct >= 70
                    ? "Great understanding! Review any missed explanation below."
                    : "Good practice! Re-read the lesson notes and try once more.";

            const reviewHtml = topic.questions
                .map((q, idx) => {
                    const ans = ui.quizAnswers[idx];
                    const ok = ans && ans.selectedIdx === q.correct_index;
                    return `
                        <div class="quiz-review-item">
                            <div style="display:flex;justify-content:space-between;gap:0.5rem;margin-bottom:0.35rem;">
                                <strong>Q${idx + 1}. ${formatInlineCode(q.question)}</strong>
                                <span style="font-weight:700;color:${ok ? "var(--accent)" : "var(--rose)"};white-space:nowrap;">${ok ? "\u2713 Correct" : "\u2717 Missed"}</span>
                            </div>
                            <div style="color:var(--text-muted);margin-bottom:0.25rem;">
                                ${ok ? "" : `Your answer: <strong>${escapeHtml(q.options[ans.selectedIdx] || "None")}</strong> &bull; `}Correct answer: <strong>${escapeHtml(q.options[q.correct_index])}</strong>
                            </div>
                            <div style="color:var(--text-muted);font-size:0.82rem;">${formatInlineCode(q.explanation)}</div>
                        </div>
                    `;
                })
                .join("");

            shell.innerHTML = `
                <div class="quiz-summary-head">
                    <span class="eyebrow">${escapeHtml(lang.name)} &bull; ${escapeHtml(topic.title)}</span>
                    <div class="quiz-score-big">${score} / ${total} (${pct}%)</div>
                    <p style="color:var(--text-muted);">${escapeHtml(verdict)}</p>
                </div>
                <div class="quiz-review-list">${reviewHtml}</div>
                <div class="quiz-actions">
                    <button type="button" class="btn btn-secondary" id="retryCurrentQuizBtn">Retry Topic Quiz</button>
                    ${
                        nextTopic
                            ? `<button type="button" class="btn btn-primary" id="nextTopicQuizBtn">Next Quiz: ${escapeHtml(nextTopic.title)} &rarr;</button>`
                            : `<a href="/learn/${escapeHtml(lang.slug)}/" class="btn btn-primary internal-nav">Review ${escapeHtml(lang.name)} Map</a>`
                    }
                </div>
            `;

            document.getElementById("retryCurrentQuizBtn")?.addEventListener("click", () => {
                startTopicQuiz(lang.slug, topic.slug);
            });
            if (nextTopic) {
                document.getElementById("nextTopicQuizBtn")?.addEventListener("click", () => {
                    startTopicQuiz(lang.slug, nextTopic.slug);
                });
            }
            return;
        }

        const q = topic.questions[ui.quizQuestionIdx];
        const currentAnswer = ui.quizAnswers[ui.quizQuestionIdx];
        const answered = currentAnswer !== undefined;
        const progressPct = Math.round(((ui.quizQuestionIdx + (answered ? 1 : 0)) / total) * 100);
        const currentScore = ui.quizAnswers.filter((a) => a.selectedIdx === a.correctIdx).length;
        const letters = ["A", "B", "C", "D"];

        const lessonBtnHtml =
            DATA.page === "language_detail"
                ? `<button type="button" class="btn btn-ghost btn-sm" id="reviewTopicInLessonBtn">Open Lesson Notes</button>`
                : `<a href="/learn/${escapeHtml(lang.slug)}/?topic=${encodeURIComponent(topic.slug)}" class="btn btn-ghost btn-sm internal-nav">Read ${escapeHtml(lang.name)} Lesson &rarr;</a>`;

        shell.innerHTML = `
            <div class="quiz-top-meta">
                <span><strong>${escapeHtml(lang.name)}</strong> &bull; ${escapeHtml(topic.title)}</span>
                <span>Question ${ui.quizQuestionIdx + 1} of ${total} &bull; Current Score: <strong>${currentScore}</strong></span>
            </div>
            <div class="quiz-progress-bar">
                <div class="quiz-progress-fill" style="width:${progressPct}%"></div>
            </div>
            <p class="quiz-question-text">${formatInlineCode(q.question)}</p>
            ${q.code_snippet ? `<pre class="code-block" style="border-radius:10px;margin-bottom:1rem;"><code>${escapeHtml(q.code_snippet)}</code></pre>` : ""}
            <div class="quiz-options">
                ${q.options
                    .map((opt, idx) => {
                        let cls = "quiz-option-btn";
                        if (answered) {
                            if (idx === q.correct_index) cls += " is-correct";
                            else if (idx === currentAnswer.selectedIdx) cls += " is-wrong";
                        }
                        return `
                            <button type="button" class="${cls}" data-opt-idx="${idx}" ${answered ? "disabled" : ""}>
                                <span class="opt-letter">${letters[idx]}</span>
                                <span>${escapeHtml(opt)}</span>
                            </button>
                        `;
                    })
                    .join("")}
            </div>
            ${
                answered
                    ? `<div class="quiz-feedback ${currentAnswer.selectedIdx === q.correct_index ? "ok" : "bad"}">
                        <strong>${currentAnswer.selectedIdx === q.correct_index ? "\u2713 Correct!" : "\u2717 Not quite."}</strong>
                        ${formatInlineCode(q.explanation)}
                       </div>`
                    : ""
            }
            <div class="quiz-actions">
                ${lessonBtnHtml}
                ${
                    answered
                        ? `<button type="button" class="btn btn-primary" id="quizNextBtn">${
                              ui.quizQuestionIdx + 1 < total ? "Next Question \u2192" : "Finish & See Score \u2192"
                          }</button>`
                        : `<span style="font-size:0.82rem;color:var(--text-muted);">Choose an option above to check your answer</span>`
                }
            </div>
        `;

        shell.querySelectorAll("[data-opt-idx]").forEach((btn) => {
            btn.addEventListener("click", () => {
                if (ui.quizAnswers[ui.quizQuestionIdx] !== undefined) return;
                ui.quizAnswers[ui.quizQuestionIdx] = {
                    selectedIdx: Number(btn.dataset.optIdx),
                    correctIdx: q.correct_index,
                };
                renderQuiz();
            });
        });

        document.getElementById("reviewTopicInLessonBtn")?.addEventListener("click", () => {
            ui.activeTopicSlug = topic.slug;
            renderVisualLearningMap();
            renderStudyWorkspace();
            document.getElementById("lesson-reader")?.scrollIntoView({ behavior: "smooth" });
        });

        document.getElementById("quizNextBtn")?.addEventListener("click", () => {
            if (ui.quizQuestionIdx + 1 < total) {
                ui.quizQuestionIdx += 1;
            } else {
                ui.quizCompleted = true;
            }
            renderQuiz();
        });
    }

    function renderQuizHistory() {
        const wrap = document.getElementById("quizHistoryWrap");
        const grid = document.getElementById("quizHistoryGrid");
        if (!wrap || !grid) return;
        const entries = Array.from(session.quizResults.values());
        if (!entries.length) {
            wrap.classList.add("hidden");
            return;
        }
        wrap.classList.remove("hidden");
        grid.innerHTML = entries
            .map(
                (e) =>
                    `<span class="history-pill"><strong>${escapeHtml(e.langName)}:</strong> ${escapeHtml(e.topicTitle)} &mdash; <strong>${e.score}/${e.total}</strong></span>`
            )
            .join("");
    }

    quizLangSelect?.addEventListener("change", () => {
        startTopicQuiz(quizLangSelect.value, null);
    });
    quizTopicSelect?.addEventListener("change", () => {
        startTopicQuiz(ui.quizLangSlug, quizTopicSelect.value);
    });
    document.getElementById("restartQuizBtn")?.addEventListener("click", () => {
        startTopicQuiz(ui.quizLangSlug, ui.quizTopicSlug);
    });

    /* ============================================================
       Floating Hover Study Timer Bubble (Synced across same tab)
       ============================================================ */
    const timerBubble = document.getElementById("timerBubble");
    const timerBubblePopover = document.getElementById("timerBubblePopover");
    const timerBubbleTime = document.getElementById("timerBubbleTime");
    const timerModeLabel = document.getElementById("timerModeLabel");
    const timerQuickPlayBtn = document.getElementById("timerQuickPlayBtn");
    const timerBubbleStartBtn = document.getElementById("timerBubbleStartBtn");
    const toggleTimerBubbleBtn = document.getElementById("toggleTimerBubbleBtn");
    const navTimerStatus = document.getElementById("navTimerStatus");

    function formatMMSS(sec) {
        const mins = String(Math.floor(sec / 60)).padStart(2, "0");
        const secs = String(sec % 60).padStart(2, "0");
        return `${mins}:${secs}`;
    }

    function getTimerLabel(mode, durationSec) {
        if (mode === "stopwatch") return "STOPWATCH";
        const mins = Math.round(durationSec / 60);
        if (mins === 15) return "SPRINT";
        if (mins === 45) return "DEEP";
        return "FOCUS";
    }

    function renderTimerBubble() {
        const formatted = formatMMSS(timer.seconds);
        if (timerBubbleTime) timerBubbleTime.textContent = formatted;
        if (timerModeLabel) timerModeLabel.textContent = timer.label;
        if (timerQuickPlayBtn) timerQuickPlayBtn.innerHTML = timer.running ? "&#10074;&#10074;" : "&#9654;";
        if (timerBubbleStartBtn) timerBubbleStartBtn.textContent = timer.running ? "Pause" : "Start";

        if (timerBubble) {
            timerBubble.classList.toggle("hidden", !timer.enabled);
            timerBubble.classList.toggle("is-running", timer.running);
        }
        if (toggleTimerBubbleBtn) {
            toggleTimerBubbleBtn.classList.toggle("is-on", timer.enabled);
            toggleTimerBubbleBtn.setAttribute("aria-pressed", String(timer.enabled));
        }
        if (navTimerStatus) {
            navTimerStatus.textContent = !timer.enabled
                ? "Off"
                : timer.running
                ? formatted
                : "Paused";
        }
        const heroTimerBtn = document.getElementById("heroStartTimerBtn");
        if (heroTimerBtn) {
            heroTimerBtn.textContent = !timer.enabled
                ? "Turn On Study Timer"
                : timer.running
                ? `Timer Running (${formatted})`
                : "Resume Study Timer";
        }
        document.querySelectorAll("#timerModePills .tb-mode").forEach((b) => {
            const isMatch =
                b.dataset.mode === timer.mode &&
                (timer.mode === "stopwatch" || Number(b.dataset.minutes) * 60 === timer.durationSec);
            b.classList.toggle("active", isMatch);
        });
    }

    function startTimerTick() {
        if (timer.intervalId) return;
        timer.running = true;
        persistTabSession();
        timer.intervalId = setInterval(() => {
            if (timer.mode === "countdown") {
                if (timer.seconds > 0) {
                    timer.seconds -= 1;
                } else {
                    stopTimerTick();
                    timer.label = "DONE!";
                }
            } else {
                timer.seconds += 1;
            }
            persistTabSession();
            renderTimerBubble();
        }, 1000);
        renderTimerBubble();
    }

    function stopTimerTick() {
        if (timer.intervalId) {
            clearInterval(timer.intervalId);
            timer.intervalId = null;
        }
        timer.running = false;
        persistTabSession();
        renderTimerBubble();
    }

    function setTimerOn(shouldStart) {
        timer.enabled = true;
        if (shouldStart && !timer.running) {
            startTimerTick();
        } else {
            persistTabSession();
            renderTimerBubble();
        }
    }

    function turnTimerOff() {
        stopTimerTick();
        timer.enabled = false;
        timerBubblePopover?.classList.add("hidden");
        persistTabSession();
        renderTimerBubble();
    }

    toggleTimerBubbleBtn?.addEventListener("click", () => {
        if (timer.enabled) turnTimerOff();
        else setTimerOn(false);
    });

    document.getElementById("heroStartTimerBtn")?.addEventListener("click", () => {
        if (!timer.enabled) setTimerOn(true);
        else if (!timer.running) startTimerTick();
        else timerBubblePopover?.classList.remove("hidden");
    });

    timerQuickPlayBtn?.addEventListener("click", (e) => {
        e.stopPropagation();
        if (timer.running) stopTimerTick();
        else startTimerTick();
    });

    timerBubbleStartBtn?.addEventListener("click", () => {
        if (timer.running) stopTimerTick();
        else startTimerTick();
    });

    document.getElementById("timerBubbleResetBtn")?.addEventListener("click", () => {
        stopTimerTick();
        timer.seconds = timer.mode === "countdown" ? timer.durationSec : 0;
        timer.label = getTimerLabel(timer.mode, timer.durationSec);
        persistTabSession();
        renderTimerBubble();
    });

    document.getElementById("timerExpandBtn")?.addEventListener("click", (e) => {
        e.stopPropagation();
        timerBubblePopover?.classList.toggle("hidden");
    });
    document.getElementById("timerCollapseBtn")?.addEventListener("click", () => {
        timerBubblePopover?.classList.add("hidden");
    });
    document.getElementById("timerOffBtn")?.addEventListener("click", turnTimerOff);

    document.getElementById("timerModePills")?.addEventListener("click", (e) => {
        const btn = e.target.closest(".tb-mode");
        if (!btn) return;
        stopTimerTick();
        timer.mode = btn.dataset.mode;
        const mins = Number(btn.dataset.minutes);
        if (timer.mode === "stopwatch") {
            timer.durationSec = 0;
            timer.seconds = 0;
        } else {
            timer.durationSec = mins * 60;
            timer.seconds = mins * 60;
        }
        timer.label = getTimerLabel(timer.mode, timer.durationSec);
        persistTabSession();
        renderTimerBubble();
    });

    // Dragging support for Floating Study Timer Bubble
    const timerBubblePill = document.getElementById("timerBubblePill");
    if (timerBubble && timerBubblePill) {
        let dragging = false;
        let startX = 0,
            startY = 0,
            origLeft = 0,
            origTop = 0;

        timerBubblePill.addEventListener("pointerdown", (e) => {
            if (e.target.closest("button")) return;
            dragging = true;
            const rect = timerBubble.getBoundingClientRect();
            startX = e.clientX;
            startY = e.clientY;
            origLeft = rect.left;
            origTop = rect.top;
            timerBubble.style.left = `${origLeft}px`;
            timerBubble.style.top = `${origTop}px`;
            timerBubble.style.right = "auto";
            timerBubble.style.bottom = "auto";
            timerBubblePill.setPointerCapture(e.pointerId);
        });

        timerBubblePill.addEventListener("pointermove", (e) => {
            if (!dragging) return;
            const dx = e.clientX - startX;
            const dy = e.clientY - startY;
            const maxX = window.innerWidth - timerBubble.offsetWidth - 8;
            const maxY = window.innerHeight - timerBubble.offsetHeight - 8;
            timerBubble.style.left = `${Math.max(8, Math.min(maxX, origLeft + dx))}px`;
            timerBubble.style.top = `${Math.max(8, Math.min(maxY, origTop + dy))}px`;
        });

        timerBubblePill.addEventListener("pointerup", () => {
            dragging = false;
        });
    }

    if (timer.enabled && timer.running) {
        timer.running = false;
        startTimerTick();
    } else {
        renderTimerBubble();
    }

    /* ============================================================
       Curated Resources Directory (Home & Language Page)
       ============================================================ */
    function renderResourceCardHtml(r) {
        const isBm = session.bookmarkedResourceIds.has(r.id);
        return `
            <article class="resource-card ${r.is_featured ? "is-featured" : ""}">
                <div class="res-top">
                    <span class="domain-tag domain-${escapeHtml(r.domain)}">${escapeHtml(r.domain_label)}</span>
                    ${r.is_featured ? `<span class="featured-tag">Featured</span>` : ""}
                </div>
                <h3>${escapeHtml(r.title)}</h3>
                <p class="res-cat">${escapeHtml(r.category_name)}</p>
                <p class="res-desc">${escapeHtml(r.description)}</p>
                <div class="res-foot">
                    <a href="${escapeHtml(r.link)}" target="_blank" rel="noopener noreferrer" class="res-link">Open Resource &rarr;</a>
                    <button type="button" class="bookmark-btn ${isBm ? "active" : ""}" data-bookmark-id="${r.id}">${isBm ? "\u2605 Saved" : "\u2606 Save"}</button>
                </div>
            </article>
        `;
    }

    function setResourceDomain(domain) {
        ui.resourceDomain = domain;
        document.querySelectorAll("#resourceDomainPills .pill-btn").forEach((btn) => {
            btn.classList.toggle("active", btn.dataset.domain === domain);
        });
        const catSelect = document.getElementById("resourceCategoryFilter");
        if (catSelect) {
            Array.from(catSelect.options).forEach((opt) => {
                if (opt.value === "all") return;
                const matches = domain === "all" || opt.dataset.domain === domain;
                opt.hidden = !matches;
            });
            if (catSelect.selectedOptions[0]?.hidden) {
                catSelect.value = "all";
                ui.resourceCategory = "all";
            }
        }
        renderResources();
    }

    function renderResources() {
        const homeGrid = document.getElementById("resourceGrid");
        if (homeGrid) {
            const q = ui.resourceQuery.trim().toLowerCase();
            const filtered = (DATA.resources || []).filter((r) => {
                if (ui.resourceDomain !== "all" && r.domain !== ui.resourceDomain) return false;
                if (ui.resourceCategory !== "all" && r.category_slug !== ui.resourceCategory) return false;
                if (ui.featuredOnly && !r.is_featured) return false;
                if (ui.bookmarkedOnly && !session.bookmarkedResourceIds.has(r.id)) return false;
                if (
                    q &&
                    !r.title.toLowerCase().includes(q) &&
                    !r.description.toLowerCase().includes(q) &&
                    !r.category_name.toLowerCase().includes(q)
                ) {
                    return false;
                }
                return true;
            });

            homeGrid.innerHTML = filtered.length
                ? filtered.map(renderResourceCardHtml).join("")
                : `<div style="grid-column:1/-1;text-align:center;padding:2.2rem;color:var(--text-muted);background:var(--surface);border:1px solid var(--border);border-radius:14px;">No resources match your current filters.</div>`;
        }

        const langResGrid = document.getElementById("langResourceGrid");
        if (langResGrid && DATA.page === "language_detail") {
            langResGrid.innerHTML = (DATA.resources || []).map(renderResourceCardHtml).join("");
        }
    }

    document.getElementById("resourceDomainPills")?.addEventListener("click", (e) => {
        const btn = e.target.closest(".pill-btn");
        if (!btn) return;
        setResourceDomain(btn.dataset.domain);
    });
    document.getElementById("resourceCategoryFilter")?.addEventListener("change", (e) => {
        ui.resourceCategory = e.target.value;
        renderResources();
    });
    document.getElementById("resourceSearch")?.addEventListener("input", (e) => {
        ui.resourceQuery = e.target.value;
        renderResources();
    });
    document.getElementById("featuredOnlyToggle")?.addEventListener("change", (e) => {
        ui.featuredOnly = e.target.checked;
        renderResources();
    });
    document.getElementById("bookmarkedOnlyToggle")?.addEventListener("change", (e) => {
        ui.bookmarkedOnly = e.target.checked;
        renderResources();
    });

    function handleBookmarkClick(e) {
        const btn = e.target.closest("[data-bookmark-id]");
        if (!btn) return;
        const id = Number(btn.dataset.bookmarkId);
        if (session.bookmarkedResourceIds.has(id)) session.bookmarkedResourceIds.delete(id);
        else session.bookmarkedResourceIds.add(id);
        persistTabSession();
        updateSessionUI();
        renderResources();
    }
    document.getElementById("resourceGrid")?.addEventListener("click", handleBookmarkClick);
    document.getElementById("langResourceGrid")?.addEventListener("click", handleBookmarkClick);

    /* ============================================================
       Add Resource Modal & Session Notes Drawer
       ============================================================ */
    const addResourceModal = document.getElementById("addResourceModal");
    function closeAddResourceModal() {
        addResourceModal?.classList.add("hidden");
    }
    document.getElementById("openAddResourceBtn")?.addEventListener("click", () => {
        document.getElementById("addResourceError")?.classList.add("hidden");
        addResourceModal?.classList.remove("hidden");
    });
    document.getElementById("closeAddResourceBtn")?.addEventListener("click", closeAddResourceModal);
    document.getElementById("cancelAddResourceBtn")?.addEventListener("click", closeAddResourceModal);
    addResourceModal?.addEventListener("click", (e) => {
        if (e.target === addResourceModal) closeAddResourceModal();
    });

    document.getElementById("addResourceForm")?.addEventListener("submit", async (e) => {
        e.preventDefault();
        const form = e.currentTarget;
        const errBox = document.getElementById("addResourceError");
        errBox.classList.add("hidden");

        try {
            const resp = await fetch("/api/resources/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": getCsrfToken(),
                },
                body: JSON.stringify({
                    title: form.title.value,
                    category_id: Number(form.category_id.value),
                    link: form.link.value,
                    description: form.description.value,
                    is_featured: form.is_featured.checked,
                }),
            });
            const data = await resp.json();
            if (!resp.ok) {
                errBox.textContent = data.error || "Unable to add resource.";
                errBox.classList.remove("hidden");
                return;
            }
            DATA.resources.unshift(data.resource);
            form.reset();
            closeAddResourceModal();
            renderResources();
        } catch (err) {
            errBox.textContent = "Network error while saving resource.";
            errBox.classList.remove("hidden");
        }
    });

    const notesDrawer = document.getElementById("notesDrawer");
    const sessionNotesInput = document.getElementById("sessionNotesInput");
    if (sessionNotesInput) {
        sessionNotesInput.value = session.notes || "";
        sessionNotesInput.addEventListener("input", (e) => {
            session.notes = e.target.value;
            persistTabSession();
        });
    }
    document.getElementById("openNotesDrawerBtn")?.addEventListener("click", () => {
        notesDrawer?.classList.remove("hidden");
    });
    document.getElementById("closeNotesDrawerBtn")?.addEventListener("click", () => {
        notesDrawer?.classList.add("hidden");
    });

    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") {
            closeAddResourceModal();
            notesDrawer?.classList.add("hidden");
            timerBubblePopover?.classList.add("hidden");
        }
    });

    /* ============================================================
       Initial Page Hydration
       ============================================================ */
    updateSessionUI();
    renderVisualLearningMap();
    renderStudyWorkspace();
    startTopicQuiz(ui.quizLangSlug, ui.quizTopicSlug);
    renderQuizHistory();
    renderResources();
})();
