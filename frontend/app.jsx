import { render } from "preact";
import { useState, useRef, useEffect, useLayoutEffect } from "preact/hooks";
import { Theme } from "./Theme";
import { Intro } from "./Intro";
import { startMotion } from "./motion";
import { Source, Preview } from "./Scan";
import { Results, Evidence, Review, Draft } from "./Review";
import { request, sourceName, sourcePayload, businessFields } from "./api";

function emptyReview() {
  return { read: {}, decisions: {}, ack: false, name: "", role: "" };
}

function App() {
  const [page, setPage] = useState("intro");
  const [origin, setOrigin] = useState("results");
  const [sessions, setSessions] = useState([]);
  const [config, setConfig] = useState({
    repos: [],
    types: [{ ma: "khong_ro", ten: "Chưa rõ" }],
    ai: "Bộ quy tắc + AI",
  });
  const [error, setError] = useState("");
  const [pending, setPending] = useState("");
  const locked = useRef(false);
  const dialog = useRef(null);
  const session = sessions[0];
  const detail = ["C1", "C2", "C3"].includes(page);
  useEffect(() => {
    startMotion();
    async function load() {
      try {
        const health = await request("/api/health");
        const [repos, options] = await Promise.allSettled([
          request("/api/demo-repos"),
          request("/api/options"),
        ]);
        const demos = repos.value?.repos || [];
        if (!repos.value || !options.value)
          setError("Một số tùy chọn chưa tải được. Tải lại trang để thử lại.");
        setConfig({
          ready: true,
          repos: demos,
          types: options.value?.loai_hinh || config.types,
          maxZipMB: options.value?.max_zip_mb,
          defaultDemo: demos.find((repo) => repo.id === "repo_c")?.id || demos[0]?.id,
          ai: health.model.provider === "fake" ? "Bộ quy tắc + AI mô phỏng" : "Bộ quy tắc + AI",
        });
      } catch (err) {
        setError(err.message);
        setConfig({ ...config, failed: true });
      }
    }
    load();
  }, []);
  useLayoutEffect(() => {
    const title = document.getElementById((detail ? "detail" : page) + "-heading");
    if (title) {
      document.title = title.textContent + " · LexFlow";
      if (page !== "intro") title.focus({ preventScroll: true });
      window.scrollTo(0, 0);
    }
  }, [page, session?.version]);
  useLayoutEffect(() => {
    if (error) document.getElementById("error").scrollIntoView({ block: "nearest" });
    if (pending) document.querySelector(".monitor.scanning")?.scrollIntoView({ block: "nearest" });
  }, [error, pending]);

  function go(next) {
    if (locked.current) return;
    if (["C1", "C2", "C3"].includes(next) && !detail) setOrigin(page);
    setError("");
    setPage(next);
  }
  function save(next) {
    setSessions((previous) =>
      [next, ...previous.filter((item) => item.scan.session_id !== next.scan.session_id)].slice(0, 5),
    );
  }
  async function run(label, action) {
    if (locked.current) return;
    locked.current = true;
    setError("");
    setPending(label);
    try {
      await action();
    } catch (err) {
      setError(err.message);
    } finally {
      locked.current = false;
      setPending("");
    }
  }
  function scanSource(form, kind, mode) {
    run("Đang quét…", async () => {
      const fields = form?.elements;
      const business = form ? businessFields(fields.entity, fields.subjects) : {};
      const source = form ? sourcePayload(kind, form, config.maxZipMB) : { demo_repo: "repo_c" };
      if (kind === "json" && business.loai_hinh === "khong_ro") delete business.loai_hinh;
      const scan = await request("/api/scan", { ...source, ...business, che_do: mode });
      save({
        scan,
        name: sourceName(scan),
        version: 0,
        time: new Date().toLocaleTimeString("vi-VN"),
        review: emptyReview(),
        business: {
          loai_hinh: business.loai_hinh ?? source.case?.loai_hinh,
          so_chu_the_luy_ke: business.so_chu_the_luy_ke ?? source.case?.so_chu_the_luy_ke,
        },
      });
      setPage("preview");
    });
  }
  function post(action, body = {}) {
    return request("/api/sessions/" + encodeURIComponent(session.scan.session_id) + "/" + action, body);
  }
  function analyze() {
    if (session.result) return go("results");
    run("Đang phân tích…", async () => {
      const result = await post("analyze");
      save({ ...session, result });
      setPage("results");
    });
  }
  function update(business) {
    run("Đang cập nhật…", async () => {
      const result = await post("business", business);
      save({
        ...session,
        result,
        business,
        version: session.version + 1,
        review: emptyReview(),
        draft: null,
      });
    });
  }
  function change(patch) {
    if (!locked.current) save({ ...session, review: { ...session.review, ...patch }, draft: null });
  }
  function confirm() {
    run("Đang tạo bản nháp…", async () => {
      const response = await post("confirm");
      const { name, role, decisions } = session.review;
      save({
        ...session,
        draft: {
          ...response,
          name: name.trim(),
          role,
          decisions,
          time: new Date().toLocaleString("vi-VN"),
        },
      });
      setPage("draft");
    });
  }
  return (
    <>
      <Theme />
      <a class="skip" href="#main">
        Đến nội dung chính
      </a>
      <header class="topbar">
        <div class="shell topbar-inner">
          <a
            class="brand"
            href="/"
            onClick={(e) => {
              e.preventDefault();
              go("intro");
            }}
          >
            <span class="brand-mark" aria-hidden="true" />
            LexFlow
          </a>
          <nav class="tools" aria-label="Công cụ">
            <button id="new-scan" disabled={!!pending} onClick={() => go("source")}>
              Quét mới
            </button>
            <button id="recent" disabled={!!pending} onClick={() => dialog.current.showModal()}>
              Lịch sử phiên
            </button>
            <button id="guide" onClick={() => document.getElementById("scope").showModal()}>
              Phạm vi rà soát
            </button>
          </nav>
          <span
            class="connection"
            id="connection"
            role="status"
            data-state={config.ready ? "online" : "offline"}
          >
            {config.ready ? "API đã kết nối" : config.failed ? "API chưa kết nối" : "Đang kết nối API"}
          </span>
        </div>
      </header>
      <main class="shell" id="main" tabIndex="-1">
        <p id="status" class="sr-only" role="status">
          {pending}
        </p>
        {error && (
          <p class="message error" role="alert" id="error">
            {error}
          </p>
        )}
        <Intro
          hidden={page !== "intro"}
          start={() => go("source")}
          canDemo={config.defaultDemo === "repo_c"}
          demo={() => {
            go("source");
            scanSource(null, "demo", "rule");
          }}
        />
        <Source
          visible={page === "source"}
          config={config}
          pending={page === "source" ? pending : ""}
          submit={scanSource}
        />
        {page === "preview" && <Preview session={session} go={go} analyze={analyze} pending={pending} />}
        {page === "results" && (
          <Results session={session} config={config} go={go} update={update} pending={pending} />
        )}
        {detail && <Evidence session={session} group={page} origin={origin} go={go} change={change} />}
        {page === "review" && (
          <Review session={session} change={change} go={go} confirm={confirm} pending={pending} />
        )}
        {page === "draft" && <Draft session={session} go={go} />}
        <dialog ref={dialog} id="history" aria-labelledby="history-title">
          <form method="dialog">
            <button>Đóng</button>
          </form>
          <h2 id="history-title">Lịch sử phiên</h2>
          <p class="hint">Tối đa 5 lượt quét gần nhất trong thẻ này. Tải lại trang sẽ xóa danh sách.</p>
          <div id="records">
            {!sessions.length && <p>Chưa có lượt quét nào.</p>}
            {sessions.map((item) => (
              <button
                onClick={() => {
                  dialog.current.close();
                  save(item);
                  go(item.draft ? "draft" : item.result ? "results" : "preview");
                }}
              >
                {item.name} · {item.time}
              </button>
            ))}
          </div>
        </dialog>
      </main>
    </>
  );
}

render(<App />, document.getElementById("root"));
