export function Intro({ hidden, start, demo, canDemo }) {
  function replay(event) {
    for (const animation of event.currentTarget.closest("figure").getAnimations({ subtree: true })) {
      if (animation instanceof CSSAnimation && !animation.effect.target.matches("figure"))
        animation.currentTime = 0;
    }
  }
  return (
    <>
      <section id="intro" hidden={hidden} aria-labelledby="intro-heading">
        <div class="hero">
          <canvas id="flow" aria-hidden="true"></canvas>
          <div>
            <h1 id="intro-heading" tabIndex="-1">
              Dữ liệu cá nhân <em>đi đâu</em> trong ứng dụng của bạn?
            </h1>
            <p>
              LexFlow đọc mã nguồn, lần theo các lời gọi API và chỉ ra dòng mã cần rà soát cùng căn cứ
              pháp lý liên quan.
            </p>
            <div class="actions">
              <button id="start" onClick={start} class="primary">
                Bắt đầu rà soát →
              </button>
              <button id="example" disabled={!canDemo} onClick={demo}>
                Thử kho mẫu
              </button>
            </div>
          </div>
          <figure class="sample">
            <figcaption>
              Ví dụ từ ứng dụng đặt sân cầu lông
              <button
                id="replay"
                onClick={replay}
                type="button"
                aria-label="Phát lại hiệu ứng quét mã"
                title="Phát lại hiệu ứng quét mã"
              >
                ↻
              </button>
            </figcaption>
            <div class="code-view">
              <code>components/DangKyForm.tsx</code>
              <pre>
                <span>09</span> &lt;label&gt;{"\n"}
                <mark>
                  <span>10</span> &lt;input type="checkbox"{"\n        "}name="dong_y"{" "}
                  <b>defaultChecked</b> /&gt;
                </mark>
                {"\n"}
                <span>11</span> &lt;/label&gt;
              </pre>
            </div>
            <div class="annotation">
              <strong>C2 · Ô đồng ý được tích sẵn</strong>
              <p>Kiểm tra xem người dùng có chủ động lựa chọn trước khi đăng ký hay không.</p>
            </div>
          </figure>
        </div>
        <div class="intro-info">
          <div>
            <h2>Ba nhóm kiểm tra</h2>
            <p>Rà soát ứng dụng Next.js và Supabase trước khi bàn giao.</p>
          </div>
          <dl>
            <div>
              <dt>C1</dt>
              <dd>Dữ liệu cá nhân được gửi ra nước ngoài qua dịch vụ nào?</dd>
            </div>
            <div>
              <dt>C2</dt>
              <dd>Ứng dụng xin và lưu sự đồng ý của người dùng ra sao?</dd>
            </div>
            <div>
              <dt>C3</dt>
              <dd>Loại hình, quy mô và dữ liệu nhạy cảm ảnh hưởng thế nào đến miễn trừ?</dd>
            </div>
          </dl>
        </div>
      </section>
      <dialog id="scope" class="scope" aria-labelledby="scope-heading">
        <form method="dialog">
          <button>Đóng</button>
        </form>
        <h2 id="scope-heading">Phạm vi rà soát</h2>
        <dl>
          <div>
            <dt>
              <code>C1</code> Chuyển dữ liệu
            </dt>
            <dd>Luồng gửi dữ liệu cá nhân ra nước ngoài.</dd>
          </div>
          <div>
            <dt>
              <code>C2</code> Sự đồng ý
            </dt>
            <dd>Cách thu thập và lưu bằng chứng đồng ý.</dd>
          </div>
          <div>
            <dt>
              <code>C3</code> Điều kiện miễn trừ
            </dt>
            <dd>Loại hình, quy mô và dữ liệu nhạy cảm.</dd>
          </div>
        </dl>
        <p>Kết luận cần được người có chuyên môn rà soát trước khi sử dụng.</p>
      </dialog>
    </>
  );
}
