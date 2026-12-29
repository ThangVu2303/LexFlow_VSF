import { statuses, businessFields } from "./api";
import { Business, Coverage, Warnings } from "./Scan";

const titles = {
  C1: "Chuyển dữ liệu ra nước ngoài",
  C2: "Xin và lưu sự đồng ý",
  C3: "Điều kiện miễn trừ",
};
const groups = Object.keys(titles);
function Continue({ session, go }) {
  return <button class="primary" onClick={() => go(session.assessment ? "summary" : "questions")}>
    {session.assessment ? "Xem đánh giá tuân thủ" : "Bổ sung thông tin"} →
  </button>;
}

function description(group, item) {
  if (group === "C1" && item.han_chot) return "Mã có luồng gửi dữ liệu cá nhân tới dịch vụ nước ngoài. Cần kiểm tra hoạt động thực tế và phạm vi áp dụng trước khi tính hạn nộp hồ sơ.";
  return item.giai_thich;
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
  const { result, business } = session;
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
          Kết quả quét mã nguồn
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
            <p class="hint">Cập nhật sẽ tính lại kết luận và đặt lại câu trả lời của phiên này.</p>
            <form
              onSubmit={(event) => {
                event.preventDefault();
                const fields = event.currentTarget.elements;
                update(businessFields(fields.entity, fields.subjects));
              }}
            >
              <Business types={config.types} initial={business} suffix="-edit" />
              <button disabled={!!pending}>{pending || "Cập nhật kết quả"}</button>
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
                <p>{description(group, finding)}</p>
                {first && (
                  <code class="location">
                    {first.file}:{first.line}
                  </code>
                )}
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
        <span>Xem bằng chứng hoặc trả lời câu hỏi để biết việc cần làm.</span>
        <Continue session={session} go={go} />
      </div>
    </section>
  );
}

export function Evidence({ session, group, go, origin }) {
  const { scan, result } = session;
  const item = result.ket_qua[group];
  return (
    <section class="evidence panel enter" key={group}>
      <div class="panel-body">
        <div class="summary">
          <button onClick={() => go(origin)}>
            ← {origin === "questions" ? "Về câu hỏi" : origin === "summary" ? "Về đánh giá" : "Về kết quả"}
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
            <p>{description(group, item)}</p>
            {item.trang_thai === "CAN_LUAT_SU" && (
              <p class="message">
                {item.review_type === "technical"
                  ? "Kiểm tra mã nguồn và các bước truyền dữ liệu còn thiếu trước khi kết luận."
                  : "Cần luật sư rà soát luồng dữ liệu và ngữ cảnh sử dụng trước khi kết luận."}
              </p>
            )}
            {item.khuyen_nghi && <p class="message">{item.khuyen_nghi}</p>}
            <h2>{item.can_cu_tham_chieu?.length ? "Căn cứ pháp lý cần đối chiếu" : "Căn cứ pháp lý"}</h2>
            {item.can_cu_tham_chieu?.length > 0 && (
              <p class="hint">Các điều khoản này giúp kiểm tra nghĩa vụ xin và lưu sự đồng ý. Chưa có kết luận vi phạm.</p>
            )}
            {item.can_cu.length || item.can_cu_tham_chieu?.length ? (
              [...item.can_cu, ...(item.can_cu_tham_chieu || [])].map((citation) => (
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
                <b>Thời hạn nếu phải nộp</b> · {item.han_chot}
              </p>
            )}
            {group !== "C1" && item.muc_phat && (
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
                  {evidence.role && <strong>{evidence.role}</strong>}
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
          </div>
        </div>
      </div>
      <div class="panel-footer">
        <button onClick={() => go("results")}>Kết quả C1–C3</button>
        <Continue session={session} go={go} />
      </div>
    </section>
  );
}
