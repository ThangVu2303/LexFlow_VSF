const demoNames = {
  repo_a: "Tiệm bánh trực tuyến",
  repo_b: "Tư vấn mua sắm bằng AI",
  repo_c: "Đặt sân cầu lông",
};
const demoDescriptions = {
  repo_a: "Cửa hàng có đăng ký tài khoản và công cụ viết mô tả sản phẩm.",
  repo_b: "Cửa hàng công nghệ có khung chat tư vấn khách hàng.",
  repo_c: "Đặt sân và tìm sân quanh bạn.",
};
const missingNames = { loai_hinh: "loại hình đơn vị", so_chu_the_luy_ke: "số chủ thể lũy kế" };
const statuses = {
  KICH_HOAT: ["Cần rà soát", "alert"],
  KICH_HOAT_NANG: ["Cần ưu tiên rà soát", "alert"],
  KHONG_KICH_HOAT: ["Chưa thấy dấu hiệu kích hoạt"],
  CAN_LUAT_SU: ["Cần ý kiến luật sư", "warning"],
  CAN_NGUOI_XAC_NHAN: ["Cần xác nhận thêm", "warning"],
  MAT_MIEN_TRU: ["Mất miễn trừ", "alert"],
  KHONG_THUOC_DIEN_MIEN: ["Không thuộc diện miễn", "alert"],
  CON_MIEN_TRU: ["Còn miễn trừ"],
};
const steps = [
  ["Đọc schema và cấu hình", "Tìm bảng, cột và kiểu dữ liệu."],
  ["Tìm lời gọi API và biểu mẫu", "Kiểm tra đích gửi và cách xin đồng ý."],
  ["AI phân loại tên cột", "Nhận diện các trường dữ liệu cá nhân."],
  ["AI kiểm chứng luồng dữ liệu", "Đối chiếu đoạn mã quanh lời gọi API."],
  ["Đối chiếu quy tắc", "Tổng hợp kết luận và căn cứ cho C1, C2, C3."],
];
async function request(path, body) {
  let options;
  if (body?.zipFile) {
    // Stream the File directly instead of copying the whole archive into a base64 string.
    const { zipFile, ...metadata } = body;
    options = {
      method: "POST",
      headers: {
        "Content-Type": "application/zip",
        "X-LexFlow-Options": encodeURIComponent(JSON.stringify(metadata)),
      },
      body: zipFile,
    };
  } else if (body !== undefined) {
    options = {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    };
  }
  let response;
  try {
    response = await fetch(path, options);
  } catch {
    throw new Error("Không kết nối được API. Kiểm tra máy chủ và thử lại.");
  }
  const payload = await response.json().catch(() => null);
  if (!response.ok || !payload) throw new Error(payload?.thong_bao || "API chưa trả về dữ liệu hợp lệ.");
  return payload;
}

function businessFields(entity, subjects) {
  return {
    loai_hinh: entity.value,
    so_chu_the_luy_ke: subjects.value === "" ? null : subjects.valueAsNumber,
  };
}

function sourcePayload(kind, form, maxZipMB) {
  switch (kind) {
    case "demo":
      return { demo_repo: form.elements.namedItem("demo").value };
    case "github":
      return { github_url: form.elements.namedItem("github").value.trim() };
    case "json": {
      let data;
      try {
        data = JSON.parse(form.elements.namedItem("json").value);
      } catch {
        throw new Error("Case JSON chưa đúng cú pháp.");
      }
      if (!data || typeof data !== "object" || Array.isArray(data))
        throw new Error("Case JSON phải là một đối tượng.");
      return { case: data };
    }
    case "zip": {
      const file = form.elements.namedItem("zip").files[0];
      if (!file || !/\.zip$/i.test(file.name) || file.size > maxZipMB * 1024 * 1024) {
        throw new Error(`Chọn một tệp ZIP có dung lượng tối đa ${maxZipMB} MB.`);
      }
      return { zipFile: file, ten_file: file.name };
    }
  }
}

function sourceName(data) {
  const name = data.nguon.ten;
  return data.nguon.loai === "demo_repo" ? demoNames[name] || name : name || "Case JSON";
}

export {
  demoNames,
  demoDescriptions,
  missingNames,
  statuses,
  steps,
  request,
  businessFields,
  sourcePayload,
  sourceName,
};
