import { useEffect, useState } from "preact/hooks";
import { statuses, businessFields } from "./api";
import { Business, Coverage, Warnings } from "./Scan";

const titles = {
  C1: "Chuyển dữ liệu ra nước ngoài",
  C2: "Xin và lưu sự đồng ý",
  C3: "Điều kiện miễn trừ",
};
const groups = Object.keys(titles);
const roles = [
  "Chủ doanh nghiệp, người đại diện",
  "Freelancer, agency bàn giao app",
  "Tech lead",
  "Cán bộ pháp chế",
];
const decisionNames = { accept: "Đã xác nhận", reject: "Đã bác bỏ" };
function active(finding) {
  return !["KHONG_KICH_HOAT", "CON_MIEN_TRU"].includes(finding.trang_thai);
}
const operations = {
  identity_document: "Ảnh giấy tờ định danh", property_write: "Gán dữ liệu vào đối tượng",
  implementation: "Dịch vụ được đăng ký", callback_input: "Dữ liệu qua hàm gọi lại",
  endpoint: "Địa chỉ cấu hình", request_setup: "Chuẩn bị yêu cầu",
  request: "Yêu cầu nội bộ", property: "Trường dữ liệu", binding: "Đối số",
  parameter_source: "Tham số", source: "Nguồn", assignment: "Gán biến",
  transformation: "Biến đổi", stringify: "Chuyển sang JSON", send: "Gửi đi",
  payload: "Nội dung gửi", outbound_field: "Trường gửi đi", return_value: "Giá trị trả về",
};
function Status({ finding }) {
  const [label, tone] = statuses[finding.trang_thai] || [finding.trang_thai];
  return (
    <span class="finding-status" data-tone={tone}>
      {label}
    </span>
  );
}

export function Results({ session, config, go, update, pending }) {
  const { result, business, review } = session;
  const items = result.ket_qua;
  const tones = groups.map((group) => statuses[items[group].trang_thai]?.[1]);
  const alerts = tones.filter((t) => t === "alert").length;
  const waiting = tones.filter((t) => t === "warning").length;
  const counts = [
    alerts && alerts + " nhóm cần rà soát",
    waiting && waiting + " nhóm chờ xác nhận",
  ].filter(Boolean);
  return (
    <section class="panel enter" id="results">
      <div class="panel-body">
        <h1 tabIndex="-1" id="results-heading">
          Kết quả rà soát
        </h1>
        <p class="hint">
          {session.name} · {result.che_do === "rule" ? "Bộ quy tắc" : config.ai}
        </p>
        <div class="summary">
          <strong>{counts.join(" · ") || "Chưa thấy dấu hiệu cần xử lý trong mã đã quét"}</strong>
          <div class="actions">
            <button onClick={() => go("preview")}>Xem lại dữ liệu</button>
            <button onClick={() => go("source")}>Quét nguồn khác</button>
          </div>
        </div>
        <div class="adjust">
          <Coverage data={result.coverage} />
          <Warnings data={result} />
          <details key={session.version}>
            <summary>Sửa thông tin đơn vị</summary>
            <p class="hint">Cập nhật sẽ tính lại kết luận và đặt lại phần duyệt của phiên này.</p>
            <form
              onSubmit={(event) => {
                event.preventDefault();
                const fields = event.currentTarget.elements;
                update(businessFields(fields.entity, fields.subjects));
              }}
            >
              <Business types={config.types} initial={business} suffix="-edit" />
              <button disabled={!!pending}>{pending || "Cập nhật kết luận"}</button>
            </form>
          </details>
        </div>
        <div class="findings">
          {groups.map((group) => {
            const finding = items[group];
            const first = finding.bang_chung[0];
            return (
              <article class="finding" key={group}>
                <div class="finding-top">
                  <strong>{group}</strong>
                  <Status finding={finding} />
                </div>
                <h2>{titles[group]}</h2>
                <p>{finding.giai_thich}</p>
                {first && (
                  <code class="location">
                    {first.file}:{first.line}
                  </code>
                )}
                {review.decisions[group] && <strong>{decisionNames[review.decisions[group]]}</strong>}
                <button
                  class="detail-link"
                  aria-label={"Xem chi tiết " + group}
                  onClick={() => go(group)}
                >
                  Xem chi tiết {group}
                  <span aria-hidden="true">→</span>
                </button>
              </article>
            );
          })}
        </div>
        {result.da_gui_ra_ngoai.length > 0 && (
          <details>
            <summary>Nội dung đã xử lý qua mô hình</summary>
            <ul>
              {result.da_gui_ra_ngoai.map((text) => (
                <li>{text}</li>
              ))}
            </ul>
          </details>
        )}
        <p class="message">{result.luu_y}</p>
      </div>
      <div class="panel-footer">
        <span>Mở từng nhóm để xem căn cứ và bằng chứng.</span>
        <button class="primary" onClick={() => go("review")}>
          Sang cổng duyệt →
        </button>
      </div>
    </section>
  );
}

function DecisionNote({ decision }) {
  return decision === "reject" ? (
    <p class="message">
      Bạn đã bác bỏ phát hiện này. Bản nháp vẫn dùng kết luận của bộ quy tắc. Quyết định chỉ được lưu
      trong phiên trên trình duyệt.
    </p>
  ) : null;
}

export function Evidence({ session, group, go, change, origin }) {
  const { scan, result, review } = session;
  const item = result.ket_qua[group];
  const decision = review.decisions[group];
  function decide(value) {
    if (decision === value) return;
    change({
      decisions: { ...review.decisions, [group]: value },
      read: { ...review.read, [group]: false },
      ack: false,
    });
  }
  return (
    <section class="evidence panel enter" key={group}>
      <div class="panel-body">
        <div class="summary">
          <button onClick={() => go(origin)}>
            ← {origin === "review" ? "Về cổng duyệt" : "Về kết quả"}
          </button>
          <div class="actions">
            {groups.map((id) => (
              <button aria-pressed={id === group} onClick={() => go(id)}>
                {id}
              </button>
            ))}
          </div>
        </div>
        <div class="review-grid">
          <div class="stack">
            <Status finding={item} />
            <h1 id="detail-heading" tabIndex="-1">
              {group} · {item.ten}
            </h1>
            <p>{item.giai_thich}</p>
            {item.trang_thai === "CAN_LUAT_SU" && (
              <p class="message">
                {item.review_type === "technical"
                  ? "Kiểm tra mã nguồn và các bước truyền dữ liệu còn thiếu trước khi kết luận."
                  : "Cần luật sư rà soát luồng dữ liệu và ngữ cảnh sử dụng trước khi kết luận."}
              </p>
            )}
            <h2>Căn cứ pháp lý</h2>
            {item.can_cu.length ? (
              item.can_cu.map((citation) => (
                <section class="citation">
                  <strong>{citation.ma}</strong>
                  <p>{citation.noi_dung}</p>
                </section>
              ))
            ) : (
              <p class="hint">Chưa có căn cứ được gắn cho kết luận này.</p>
            )}
            {item.han_chot && (
              <p>
                <b>Thời hạn</b> · {item.han_chot}
              </p>
            )}
            {item.muc_phat && (
              <p>
                <b>Mức phạt tham khảo</b> · {item.muc_phat}
              </p>
            )}
            {item.nhom_nhay_cam?.length > 0 && (
              <p>Nhóm nhạy cảm · {item.nhom_nhay_cam.join(", ").replaceAll("_", " ")}</p>
            )}
          </div>
          <div class="stack">
            <h2>Bằng chứng trong mã nguồn</h2>
            {item.bang_chung.length ? (
              item.bang_chung.map((evidence) => (
                <div class="code-view">
                  <code>
                    {evidence.file}:{evidence.line}
                  </code>
                  {evidence.dich && <p>
                    {evidence.gaps?.includes("runtime_config") ? "Đích theo cấu hình" : "Đích"} · {evidence.dich}
                  </p>}
                  {evidence.truong_ca_nhan?.length > 0 && <p>{evidence.truong_ca_nhan.join(", ")}</p>}
                  {evidence.thieu_bang_chung && <p>{evidence.thieu_bang_chung}</p>}
                  {evidence.snippet && <pre>{evidence.snippet}</pre>}
                  {evidence.data_flow?.length > 1 && (
                    <details>
                      <summary>Truy vết luồng dữ liệu · {evidence.data_flow.length} đoạn mã</summary>
                      {evidence.data_flow.map((step) => (
                        <div>
                          <code>{step.file}:{step.line} · {operations[step.operation] || step.operation}</code>
                          <pre>{step.text}</pre>
                        </div>
                      ))}
                    </details>
                  )}
                  {evidence.doan_ma?.length > 0 && evidence.thieu_bang_chung && (
                    <details>
                      <summary>Trích đoạn cần xác minh</summary>
                      {evidence.doan_ma.map((row) => <pre>{row.file}:{row.line} · {row.text}</pre>)}
                    </details>
                  )}
                </div>
              ))
            ) : (
              <p class="hint">{group === "C2" && item.next_action === "confirm_basis"
                ? "Chưa tìm thấy bản ghi đồng ý liên quan. Hãy đối chiếu biểu mẫu, hồ sơ hoặc hệ thống lưu riêng."
                : "Không có trích đoạn bằng chứng cho kết luận này."}</p>
            )}
            {group === "C3" && (
              <details>
                <summary>Xem toàn bộ cột đã quét</summary>
                <ul>
                  {scan.cot.map((col) => (
                    <li>
                      {col.table}.{col.column}
                    </li>
                  ))}
                </ul>
              </details>
            )}
            {active(item) && (
              <div class="stack decision">
                <h3>Bạn đồng ý với phát hiện này không?</h3>
                <div class="actions">
                  <button aria-pressed={decision === "accept"} onClick={() => decide("accept")}>
                    {decision === "accept" ? "✓ Đã xác nhận" : "Xác nhận"}
                  </button>
                  <button aria-pressed={decision === "reject"} onClick={() => decide("reject")}>
                    {decision === "reject" ? "Đã bác bỏ" : "Bác bỏ"}
                  </button>
                </div>
                <DecisionNote decision={decision} />
              </div>
            )}
          </div>
        </div>
      </div>
      <div class="panel-footer">
        <button onClick={() => go("results")}>Kết quả C1–C3</button>
        <button class="primary" onClick={() => go("review")}>
          Sang cổng duyệt →
        </button>
      </div>
    </section>
  );
}

export function Review({ session, change, go, confirm, pending }) {
  const { result, review } = session;
  const required = groups.filter((group) => active(result.ket_qua[group]));
  const readCount = required.filter((group) => review.read[group]).length;
  const ready =
    readCount === required.length && review.name.trim() && review.role && review.ack && !pending;
  return (
    <section id="review" class="panel enter">
      <div class="panel-body">
        <button onClick={() => go("results")}>← Về kết quả</button>
        <h1 id="review-heading" tabIndex="-1">
          Cổng duyệt kết luận
        </h1>
        <p>
          {session.name} · Đã đọc {readCount}/{required.length} phát hiện cần duyệt
        </p>
        <div class="review-grid">
          <div class="stack">
            <h2>Phát hiện cần xem lại</h2>
            {!required.length && <p>Không có phát hiện cần đánh dấu đã đọc.</p>}
            {required.map((group) => {
              const item = result.ket_qua[group];
              return (
                <article class="stack review-row">
                  <div class="finding-top">
                    <strong>
                      {group} · {titles[group]}
                    </strong>
                    <Status finding={item} />
                  </div>
                  <p>{item.giai_thich}</p>
                  <DecisionNote decision={review.decisions[group]} />
                  {review.decisions[group] === "accept" && <p>Đã xác nhận ở màn chi tiết.</p>}
                  <div class="actions">
                    <button onClick={() => go(group)}>Bằng chứng {group}</button>
                    <label class="confirm-label">
                      <input
                        type="checkbox"
                        checked={!!review.read[group]}
                        onChange={(e) =>
                          change({ read: { ...review.read, [group]: e.target.checked }, ack: false })
                        }
                      />
                      Đã đọc {group}
                    </label>
                  </div>
                </article>
              );
            })}
          </div>
          <form
            id="approval"
            class="stack"
            onSubmit={(e) => {
              e.preventDefault();
              if (ready) confirm();
            }}
          >
            <h2>Người chịu trách nhiệm</h2>
            <div>
              <label for="reviewer">Họ và tên</label>
              <input
                id="reviewer"
                required
                value={review.name}
                onInput={(e) => change({ name: e.target.value })}
              />
            </div>
            <div>
              <label for="role">Vai trò</label>
              <select
                id="role"
                required
                value={review.role}
                onChange={(e) => change({ role: e.target.value })}
              >
                <option value="">Chọn vai trò</option>
                {roles.map((role) => (
                  <option>{role}</option>
                ))}
              </select>
            </div>
            <label class="confirm-label">
              <input
                type="checkbox"
                checked={review.ack}
                onChange={(e) => change({ ack: e.target.checked })}
              />
              Tôi đã đọc bằng chứng và chịu trách nhiệm về việc sử dụng bản nháp.
            </label>
            <p class="hint">
              Tên, vai trò và lựa chọn duyệt chỉ lưu trong thẻ này. Bản nháp dựa trên kết luận mới nhất
              của bộ quy tắc.
            </p>
          </form>
        </div>
      </div>
      <div class="panel-footer">
        <span>
          {ready
            ? "Sẵn sàng tạo bản nháp."
            : "Đánh dấu đã đọc, điền tên, chọn vai trò và xác nhận trách nhiệm."}
        </span>
        <button form="approval" class="primary" disabled={!ready}>
          {pending || "Xác nhận kết luận"}
        </button>
      </div>
    </section>
  );
}

export function Draft({ session, go }) {
  const { draft } = session;
  const [url, setUrl] = useState("");
  useEffect(() => {
    const link = URL.createObjectURL(
      new Blob([draft.ban_nhap_markdown], { type: "text/markdown;charset=utf-8" }),
    );
    setUrl(link);
    return () => URL.revokeObjectURL(link);
  }, [draft]);
  return (
    <section id="draft" class="panel enter">
      <div class="panel-body">
        <h1 id="draft-heading" tabIndex="-1">
          Bản nháp hồ sơ đánh giá tác động
        </h1>
        <p>
          Người duyệt · {draft.name} · {draft.role} · {draft.time}
        </p>
        {groups
          .filter((group) => draft.decisions[group] === "reject")
          .map((group) => (
            <p class="message">
              {group} đã bị bác bỏ trong phiên. Bản nháp vẫn dùng kết luận của bộ quy tắc.
            </p>
          ))}
        <pre class="draft-text">{draft.ban_nhap_markdown}</pre>
      </div>
      <div class="panel-footer">
        <button onClick={() => go("results")}>Xem lại kết quả</button>
        <a class="download primary" href={url} download="LexFlow-DPIA-ban-nhap.md">
          Tải bản nháp (.md)
        </a>
      </div>
    </section>
  );
}
