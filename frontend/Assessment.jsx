import { Business } from "./Scan";
import { businessFields } from "./api";

const groups = {
  C1: "Chuyển dữ liệu ra nước ngoài",
  C2: "Xin và lưu sự đồng ý",
  C3: "Điều kiện miễn trừ",
};
const note =
  "Đánh giá sơ bộ dựa trên mã đã quét và thông tin bạn cung cấp. LexFlow chưa kiểm chứng hồ sơ thực tế. Kết quả không thay thế ý kiến pháp lý.";

function visible(rows, values) {
  const answers = {},
    questions = [];
  for (const q of rows) {
    if (!Object.entries(q.when).every(([key, expected]) => [expected].flat().includes(answers[key])))
      continue;
    questions.push(q);
    if (values[q.key] !== undefined) answers[q.key] = values[q.key];
  }
  return { questions, answers };
}

export function Questions({ session, config, go, assess, change, pending }) {
  const { result, answers } = session;
  const { questions } = visible(result.questions, answers);
  const required = questions.filter((q) => q.options);
  const count = required.filter((q) => answers[q.key]).length;
  const business = session.formBusiness || session.business;
  function edit(event) {
    const fields = event.currentTarget.elements;
    const { name, value } = event.target;
    const next = visible(result.questions, { ...answers, [name]: value });
    change(next.answers, businessFields(fields.entity, fields.subjects));
  }
  return (
    <form
      id="questions"
      class="panel enter guided"
      onInput={edit}
      onSubmit={(event) => {
        event.preventDefault();
        assess(answers, business);
      }}
    >
      <div class="panel-body">
        <button type="button" onClick={() => go("results")}>
          ← Kết quả quét
        </button>
        <h1 tabIndex="-1" id="questions-heading">
          Bổ sung thông tin thực tế
        </h1>
        <p class="hint">
          Chọn “Chưa rõ” khi bạn chưa có thông tin. LexFlow sẽ chỉ ra việc cần kiểm tra tiếp theo. Mỗi lượt
          đánh giá dùng một bộ câu trả lời. Nếu các dịch vụ có cách xử lý khác nhau, hãy đánh giá và tải báo
          cáo riêng cho từng trường hợp.
        </p>
        <div class="progress-line" aria-live="polite">
          <progress value={count} max={required.length} aria-label="Số câu đã trả lời" />
          <strong>
            {count}/{required.length} câu bắt buộc
          </strong>
        </div>
        {Object.entries(groups).map(([id, title]) => {
          const rows = questions.filter((q) => q.group === id);
          if (!rows.length) return null;
          const targets = [...new Set(result.ket_qua[id].bang_chung.map((e) => e.dich).filter(Boolean))];
          return (
            <section key={id} class="guide-section">
              <div>
                <h2>
                  {id} · {title}
                </h2>
                {targets.length > 0 && <p class="hint">Đích trong mã · {targets.slice(0, 3).join(", ")}</p>}
                <button type="button" class="detail-link" onClick={() => go(id)}>
                  Xem bằng chứng {id} →
                </button>
              </div>
              <div class="stack">
                {id === "C3" && (
                  <div>
                    <Business types={config.types} initial={business} suffix="-guide" />
                    <p class="hint">
                      Đếm mỗi người một lần trong toàn bộ thời gian xử lý dữ liệu. Để trống nếu chưa rõ.
                    </p>
                  </div>
                )}
                {rows.map((q) => (
                  <fieldset key={q.key}>
                    <legend>{q.title}</legend>
                    {q.hint && (
                      <p class="hint" id={q.key + "-help"}>
                        {q.hint}
                      </p>
                    )}
                    {q.options ? (
                      Object.entries(q.options).map(([value, label]) => (
                        <label class="answer" key={value}>
                          <input
                            type="radio"
                            name={q.key}
                            required
                            value={value}
                            checked={answers[q.key] === value}
                            aria-describedby={q.hint ? q.key + "-help" : undefined}
                          />
                          {label}
                        </label>
                      ))
                    ) : (
                      <input
                        type="date"
                        name={q.key}
                        aria-label={q.title}
                        value={answers[q.key] || ""}
                        max={result.today}
                      />
                    )}
                  </fieldset>
                ))}
              </div>
            </section>
          );
        })}
      </div>
      <div class="panel-footer">
        <span>Đánh giá lại bằng bộ quy tắc, không gọi thêm AI.</span>
        <button class="primary" disabled={!!pending}>
          {pending || "Đánh giá tuân thủ →"}
        </button>
      </div>
    </form>
  );
}

function locations(finding) {
  return [
    ...new Set(
      finding.bang_chung
        .filter((e) => e.file)
        .map((e) =>
          [e.file + (e.line ? ":" + e.line : ""), e.role, e.dich, e.truong_ca_nhan?.join(", ")]
            .filter(Boolean)
            .join(" · "),
        ),
    ),
  ];
}

function download(session) {
  const { assessment, result } = session;
  const lines = [
    "# LexFlow · Báo cáo tuân thủ",
    "",
    session.name + " · " + assessment.date,
    "",
    note,
    ...result.canh_bao,
  ];
  for (const [id, title] of Object.entries(groups)) {
    const item = assessment.items[id];
    const refs = locations(result.ket_qua[id]);
    lines.push(
      "",
      "## " + id + " · " + title,
      "",
      "**" + item.title + "**",
      "",
      item.reason,
      "",
      "### Việc cần làm",
      item.action,
      "",
      "Căn cứ đối chiếu · " + item.reference,
      "",
      "### Thông tin do người dùng cung cấp",
      ...(!assessment.answers.some((a) => a.group === id) ? ["Không có câu hỏi bổ sung cho nhóm này."] : []),
      ...assessment.answers.filter((a) => a.group === id).map((a) => "- " + a.title + " — " + a.answer),
      "",
      "### Bằng chứng trong mã nguồn",
      ...(id === "C3" && result.ket_qua.C3.nhom_nhay_cam?.length
        ? ["Nhóm dữ liệu · " + result.ket_qua.C3.nhom_nhay_cam.join(", ")]
        : []),
      ...(refs.length ? refs.map((ref) => "- " + ref) : ["Chưa có vị trí cụ thể."]),
    );
  }
  const link = document.createElement("a");
  const safe = lines.map((line) =>
    line
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll("[", "&#91;")
      .replace(/[\r\n]/g, " "),
  );
  link.href = URL.createObjectURL(new Blob([safe.join("\n")], { type: "text/markdown;charset=utf-8" }));
  link.download = "LexFlow-" + assessment.date + ".md";
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

export function Summary({ session, go }) {
  const { assessment, result } = session;
  return (
    <section id="summary" class="panel enter guided">
      <div class="panel-body">
        <button onClick={() => go("questions")}>← Sửa câu trả lời</button>
        <h1 id="summary-heading" tabIndex="-1">
          Đánh giá tuân thủ
        </h1>
        <p class="hint">
          {session.name} · {assessment.date}
        </p>
        <p class="message">{note}</p>
        {result.canh_bao.map((text) => (
          <p class="hint">{text}</p>
        ))}
        {Object.entries(groups).map(([id, title]) => {
          const item = assessment.items[id];
          const log = assessment.answers.filter((a) => a.group === id);
          return (
            <article key={id} class="guide-section">
              <div>
                <h2>
                  {id} · {title}
                </h2>
                <p class="hint">{item.reference}</p>
                <button class="detail-link" onClick={() => go(id)}>
                  Xem bằng chứng {id} →
                </button>
              </div>
              <div class="stack">
                <strong class="finding-status" data-tone={item.tone}>
                  {item.title}
                </strong>
                <p>{item.reason}</p>
                <div class="remedy">
                  <h3>Việc cần làm</h3>
                  <p>{item.action}</p>
                </div>
                {!!log.length && (
                  <details>
                    <summary>Thông tin đã cung cấp</summary>
                    {log.map((a) => (
                      <p>
                        {a.title} · <b>{a.answer}</b>
                      </p>
                    ))}
                  </details>
                )}
              </div>
            </article>
          );
        })}
      </div>
      <div class="panel-footer">
        <button onClick={() => go("results")}>Kết quả quét</button>
        <button class="primary" onClick={() => download(session)}>
          Tải báo cáo (.md)
        </button>
      </div>
    </section>
  );
}
