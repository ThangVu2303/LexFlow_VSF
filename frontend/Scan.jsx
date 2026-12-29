import { useState, useEffect, useRef } from "preact/hooks";
import { steps, demoNames, demoDescriptions, missingNames } from "./api";

export function Business({ types, initial = {}, suffix = "" }) {
  return (
    <div class="field-grid">
      <div>
        <label for={"entity" + suffix}>Loại hình</label>
        <select id={"entity" + suffix} name="entity" defaultValue={initial.loai_hinh || "khong_ro"}>
          {types.map((type) => (
            <option
              key={type.ma}
              value={type.ma}
              selected={type.ma === (initial.loai_hinh || "khong_ro")}
            >
              {type.ten}
            </option>
          ))}
        </select>
      </div>
      <div>
        <label for={"subjects" + suffix}>Số chủ thể lũy kế</label>
        <input
          id={"subjects" + suffix}
          name="subjects"
          type="number"
          min="0"
          max="9007199254740991"
          defaultValue={initial.so_chu_the_luy_ke ?? ""}
          placeholder="Ví dụ 4200"
        />
      </div>
    </div>
  );
}

const methods = {
  native: "AST chuyên biệt", generic: "AST tổng quát", schema: "Lược đồ SQL",
  config: "Cấu hình", regex: "Dò mẫu", error: "Lỗi cú pháp", candidate: "Cần kiểm tra",
  unsupported: "Chưa có bộ phân tích", budget: "Vượt giới hạn phân tích",
};
const skipped = {
  private: "Tệp riêng tư", generated: "Thư viện và bản dựng", asset: "Tài nguyên",
  binary: "Nhị phân", large: "Quá lớn", unreadable: "Không đọc được",
  duplicate: "Trùng đường dẫn", link: "Liên kết",
};

export function Coverage({ data }) {
  if (!data) return null;
  return (
    <details class="coverage" open={data.gaps > 0}>
      <summary>
        Phạm vi quét · {data.loaded}/{data.total} tệp đã đọc
      </summary>
      {data.frameworks.length > 0 && <p class="hint">Dấu hiệu framework · {data.frameworks.join(", ")}</p>}
      <dl>
        {data.languages.map((lang) => (
          <div key={lang.id}>
            <dt>{lang.name}</dt>
            <dd>{Object.entries(lang.methods).map(([key, n]) => n + " · " + methods[key]).join(", ")}</dd>
          </div>
        ))}
      </dl>
      {data.total > data.loaded && (
        <p class="hint">Đã bỏ qua · {Object.entries(data.skipped).map(([k,n]) => (skipped[k] || k) + " (" + n + ")").join(", ")}</p>
      )}
      {data.skipped_examples.length > 0 && <p class="hint">{data.skipped_examples.join(", ")}</p>}
      {data.partial_examples?.length > 0 && (
        <details>
          <summary>Một số tệp cần đối chiếu</summary>
          <ul class="data-list">
            {data.partial_examples.map((row) => (
              <li>{row.file} · {methods[row.method]}</li>
            ))}
          </ul>
        </details>
      )}
    </details>
  );
}

export function Warnings({ data }) {
  return (
    <>
      {data.thieu_thong_tin.length > 0 && (
        <p class="message">
          Thông tin cần bổ sung —{" "}
          {data.thieu_thong_tin.map((field) => missingNames[field] || field).join(", ")}.
        </p>
      )}
      {data.canh_bao.map((message) => (
        <p class="message">{message}</p>
      ))}
    </>
  );
}

function Trace({ scan, pending }) {
  const reel = useRef(null);
  const files = scan
    ? [
        ...new Set(
          [...scan.loi_goi_ra_ngoai, ...scan.dong_y.tich_san, ...scan.dong_y.im_lang_dong_y, ...scan.cot]
            .map((item) => item.file)
            .filter(Boolean),
        ),
      ].slice(0, 4)
    : [];
  useEffect(() => {
    if (files.length < 2) return;
    const reduce = matchMedia("(prefers-reduced-motion: reduce)");
    let animation;
    function play() {
      animation?.cancel();
      if (reduce.matches) return;
      const frames = files.flatMap((_, index) => {
        const transform = "translateY(-" + index * 24 + "px)";
        return [
          { transform, offset: index / files.length },
          { transform, offset: (index + 0.82) / files.length },
        ];
      });
      frames.push({ transform: "translateY(-" + files.length * 24 + "px)", offset: 1 });
      animation = reel.current.animate(frames, {
        duration: files.length * 1250,
        iterations: pending ? Infinity : 1,
      });
    }
    play();
    reduce.addEventListener("change", play);
    return () => {
      animation?.cancel();
      reduce.removeEventListener("change", play);
    };
  }, [scan, pending]);
  return (
    <div class="scan-strip" aria-hidden="true">
      <div id="signal">
        {Array.from({ length: 48 }, (_, i) => (
          <i
            style={{ height: 18 + 75 * Math.sin(i * 0.79) ** 2 + "%", animationDelay: -i * 48 + "ms" }}
          />
        ))}
      </div>
      {files.length > 0 && (
        <div id="trace">
          <div ref={reel}>
            {files.concat(files[0]).map((name) => (
              <code>{name}</code>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function Monitor({ scan, mode, pending, result }) {
  const rule = mode === "rule";
  return (
    <aside class={"monitor" + (pending ? " scanning" : "")}>
      <h2 id="monitor-title">{pending || "Tiến trình rà soát"}</h2>
      <Trace scan={scan} pending={pending} />
      <ol class="timeline">
        {steps.map(([title, description], index) => {
          const ai = index === 2 || index === 3;
          const skipped =
            ai &&
            (rule ||
              (scan && !scan.se_gui_ra_ngoai[index === 2 ? "model_phan_loai" : "model_kiem_chung"]));
          const done = scan && (index < 2 || result);
          const running = pending && !skipped && !done && (scan || index < 2);
          return (
            <li key={index} class={skipped ? "skipped" : done ? "done" : running ? "now" : "wait"}>
              <span class="dot">{skipped ? "–" : done ? "✓" : index + 1}</span>
              <div>
                <strong>{title}</strong>
                {skipped && <small>Bỏ qua</small>}
                {running && <small class="pulse">Đang chạy</small>}
                <p>{description}</p>
              </div>
            </li>
          );
        })}
      </ol>
      <p id="mode-note">
        {rule
          ? "Chế độ bộ quy tắc bỏ qua hai bước AI."
          : "Bạn quyết định gửi dữ liệu cho AI sau khi xem trước."}
      </p>
    </aside>
  );
}

export function Source({ visible, config, pending, submit }) {
  const [source, setSource] = useState("demo");
  const [mode, setMode] = useState("rule");
  const [demo, setDemo] = useState("");
  const selected = demo || config.defaultDemo;
  return (
    <div hidden={!visible}>
      <header class="page-heading">
        <h1>Rà soát mã nguồn</h1>
        <p>Truy vết dữ liệu cá nhân và kiểm tra nghĩa vụ bảo vệ dữ liệu.</p>
      </header>
      <div class="workspace" data-stage="source">
        <section class="panel enter" id="source" aria-busy={pending ? "true" : undefined}>
          <form
            id="scan-form"
            onSubmit={(e) => {
              e.preventDefault();
              submit(e.currentTarget, source, mode);
            }}
          >
            <fieldset disabled={!!pending}>
              <div class="panel-body">
                <h2 tabIndex="-1" id="source-heading">
                  Chọn nguồn mã
                </h2>
                <fieldset class="source-picker">
                  <legend class="sr-only">Loại nguồn</legend>
                  {Object.entries({
                    demo: "Kho demo",
                    github: "GitHub",
                    zip: "Tệp ZIP",
                    json: "Case JSON",
                  }).map(([key, label]) => (
                    <label>
                      <input
                        type="radio"
                        name="source"
                        value={key}
                        checked={source === key}
                        onChange={() => setSource(key)}
                      />
                      <span>{label}</span>
                    </label>
                  ))}
                </fieldset>
                <div class="source-field" hidden={source !== "demo"}>
                  <label for="demo">Kho mã mẫu</label>
                  <select
                    id="demo"
                    disabled={source !== "demo"}
                    value={selected}
                    onChange={(e) => setDemo(e.target.value)}
                  >
                    {config.repos.map((repo) => (
                      <option value={repo.id}>{demoNames[repo.id] || repo.id}</option>
                    ))}
                    {!config.repos.length && <option value="">Chưa có kho demo</option>}
                  </select>
                  <p class="hint">
                    {demoDescriptions[selected] || config.repos.find((r) => r.id === selected)?.mo_ta}
                  </p>
                </div>
                <div class="source-field" hidden={source !== "github"}>
                  <label for="github">URL kho GitHub công khai</label>
                  <input
                    id="github"
                    type="url"
                    required
                    disabled={source !== "github"}
                    placeholder="https://github.com/chu-so-huu/ten-kho"
                  />
                </div>
                <div class="source-field" hidden={source !== "zip"}>
                  <label for="zip">Tải kho mã dạng ZIP</label>
                  <input id="zip" type="file" accept=".zip" required disabled={source !== "zip"} />
                  <p class="hint">
                    {config.maxZipMB
                      ? `Tối đa ${config.maxZipMB} MB. Nên loại bỏ node_modules, .git và thư mục build trước khi nén.`
                      : "Chưa tải được giới hạn ZIP. Hãy tải lại trang."}
                  </p>
                </div>
                <div class="source-field" hidden={source !== "json"}>
                  <label for="json">Nội dung case JSON</label>
                  <textarea id="json" rows="5" required disabled={source !== "json"} />
                  <p class="hint">Nhập một đối tượng có các trường mo_ta, schema và code.</p>
                </div>
                <details class="business" open={matchMedia("(min-width:761px)").matches}>
                  <summary>
                    Thông tin đơn vị <small>Không bắt buộc</small>
                  </summary>
                  <Business types={config.types} />
                </details>
              </div>
              <div class="panel-footer">
                <div>
                  <label for="mode">Chế độ phân tích</label>
                  <select id="mode" value={mode} onChange={(e) => setMode(e.target.value)}>
                    <option value="rule">Bộ quy tắc</option>
                    <option value="hybrid">{config.ai}</option>
                  </select>
                </div>
                <button
                  id="scan-button"
                  class="primary"
                  disabled={!config.ready || (source === "demo" && !selected) || (source === "zip" && !config.maxZipMB)}
                >
                  {pending || "Quét mã nguồn →"}
                </button>
              </div>
            </fieldset>
          </form>
        </section>
        <Monitor mode={mode} pending={pending} />
      </div>
    </div>
  );
}

export function Preview({ session, pending, go, analyze }) {
  const { scan, result } = session;
  const { dong_y: consent, thong_ke: stats, se_gui_ra_ngoai: out } = scan;
  return (
    <section id="preview" class="panel enter">
      <div class="panel-body">
        <h1 tabIndex="-1" id="preview-heading">
          Xem trước dữ liệu
        </h1>
        <p class="hint">
          {session.name} · {result ? "Đã phân tích" : "Đã quét tĩnh, chưa gọi mô hình."}
        </p>
        <dl class="metrics">
          {[
            ["Tệp đã đọc", stats.so_file],
            ["Cột tìm thấy", stats.so_cot],
            ["Lời gọi cần kiểm tra", stats.so_loi_goi_ra_ngoai],
          ].map(([label, value]) => (
            <div>
              <dt>{label}</dt>
              <dd>{value}</dd>
            </div>
          ))}
        </dl>
        <Coverage data={scan.coverage} />
        <div class="review-grid">
          <div class="static-scan">
            <Monitor scan={scan} result={result} pending={pending} mode={scan.che_do} />
            <h3>Phát hiện khi quét tĩnh</h3>
            <ul class="data-list">
              {scan.loi_goi_ra_ngoai.map((call) => (
                <li>
                  {call.file}:{call.line} → {call.dich}
                </li>
              ))}
              {scan.candidates?.map((item) => (
                <li>{item.file}:{item.line} · Đoạn mã gợi ý, chưa xác minh được lời gọi</li>
              ))}
              {consent.tich_san.map((item) => (
                <li>
                  {item.file}:{item.line} · Ô đồng ý tích sẵn
                </li>
              ))}
              {consent.im_lang_dong_y.map((item) => (
                <li>
                  {item.file}:{item.line} · Im lặng được coi là đồng ý
                </li>
              ))}
              <li>
                {consent.bang
                  ? "Nhật ký đồng ý · " +
                    consent.bang +
                    (consent.du_3_truong ? " (đủ 3 trường)" : " (thiếu trường)")
                  : "Chưa thấy bảng nhật ký đồng ý."}
              </li>
            </ul>
            <details>
              <summary>Các cột dữ liệu ({scan.cot.length})</summary>
              <ul class="data-list">
                {scan.cot.map((item) => (
                  <li>
                    {item.table}.{item.column} {item.file && "· " + item.file + ":" + item.line}
                  </li>
                ))}
              </ul>
            </details>
          </div>
          <div class="outgoing">
            <h3>Dữ liệu gửi cho mô hình</h3>
            {[
              ["Phân loại", out.model_phan_loai],
              ["Kiểm chứng", out.model_kiem_chung],
            ].map(
              ([label, part]) =>
                part && (
                  <details open>
                    <summary>
                      {label} {part.model}
                    </summary>
                    <ul class="data-list">
                      {part.noi_dung.map((value) => (
                        <li>{value}</li>
                      ))}
                    </ul>
                    <p>{part.kem_ten_cot_ca_nhan}</p>
                    {part.doan_code?.map((code) => (
                      <details>
                        <summary>
                          {code.file} · dòng {code.tu_dong}–{code.den_dong}
                        </summary>
                        <pre class="snippet">{code.text}</pre>
                      </details>
                    ))}
                  </details>
                ),
            )}
            <p class="privacy">{out.khong_gui}</p>
          </div>
        </div>
        <Warnings data={result || scan} />
      </div>
      <div class="panel-footer">
        <button onClick={() => go("source")}>Sửa nguồn</button>
        <button class="primary" disabled={!!pending} onClick={analyze}>
          {pending || (result ? "Về kết quả" : "Phân tích")}
        </button>
      </div>
    </section>
  );
}
