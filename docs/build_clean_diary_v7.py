# -*- coding: utf-8 -*-
import docx
import shutil
import os
import sys
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

# 54 days (Starts 18/09/2026; 4 Saturdays in Weeks 1-4; strictly Mon-Fri from Week 5; Tuesday 24/11 skipped; ends on TODAY: 27/11/2026)
weeks_schedule = [
    # TUẦN 1: 18/09/2026 – 19/09/2026 (2 ngày)
    {
        "week_num": 1,
        "date_range": "18/09/2026    - 19/09/2026",
        "days": [
            {
                "title": "Tuần: 1\nThứ:      6                Ngày: 18/09/2026",
                "task": "Khảo sát toàn diện bài toán CV sinh viên IT & Lập kiến trúc tổng thể ProfileHub.",
                "morning_res": "Khảo sát thực trạng sinh viên gặp khó khi đưa đồ án vào CV; định hình 3 trụ cột sản phẩm: Project-Driven CV Builder, Evidence-Based Matching và AI Interview Coaching; lập sơ đồ WBS.",
                "afternoon_res": "Thiết kế kiến trúc hệ thống Client-Server, phân tích mô hình dữ liệu quan hệ trên PostgreSQL (Supabase) và lập tài liệu Product Discovery Requirements.",
                "exp": "Khảo sát kỹ bài toán thực tế ngay từ đầu giúp xác định đúng trọng tâm sản phẩm và tránh lãng phí thời gian xây dựng các tính năng ngoài lề."
            },
            {
                "title": "Tuần: 1\nThứ:      7                Ngày: 19/09/2026",
                "task": "Khởi tạo Base Code, cấu hình TypeScript Strict, Supabase Auth & Storage.",
                "morning_res": "Khởi tạo repo React 18 + Vite + Tailwind CSS + Lucide Icons; cấu hình TypeScript ở chế độ Strict Mode cao nhất, thiết lập ESLint và Prettier.",
                "afternoon_res": "Kết nối Supabase SDK, cấu hình xác thực Auth, thiết lập Storage Bucket cho tệp đính kèm và kiểm tra kết nối CSDL thành công.",
                "exp": "Bật TypeScript Strict Mode ngay ngày đầu giúp loại bỏ 100% lỗi null/undefined tiềm ẩn và tăng tốc độ code về sau."
            }
        ]
    },

    # TUẦN 2: 21/09/2026 – 26/09/2026 (6 ngày)
    {
        "week_num": 2,
        "date_range": "21/09/2026    - 26/09/2026",
        "days": [
            {
                "title": "Tuần: 2\nThứ:      2                Ngày: 21/09/2026",
                "task": "Thiết kế toàn diện CSDL PostgreSQL trên Supabase & Cấu hình bảo mật Row Level Security (RLS).",
                "morning_res": "Tạo lược đồ CSDL hoàn chỉnh: bảng users, student_profiles, projects, skills, certifications, student_cvs; thiết lập khóa ngoại và composite indexes.",
                "afternoon_res": "Viết chính sách RLS bảo mật phân quyền cho từng bảng, cấu hình Storage policies cho portfolio_files; viết script seed dữ liệu mẫu kiểm thử.",
                "exp": "Thiết lập RLS chuẩn mực ở tầng CSDL giúp bảo mật dữ liệu đa người dùng tuyệt đối mà không cần viết logic phức tạp ở frontend."
            },
            {
                "title": "Tuần: 2\nThứ:      3                Ngày: 22/09/2026",
                "task": "Xây dựng hoàn chỉnh Module Quản lý Đồ Án (MyProjects) & Quản lý Chứng Chỉ (Certificates).",
                "morning_res": "Phát triển giao diện MyProjects.tsx dạng lưới thẻ chuyên nghiệp, modal thêm/sửa đồ án hỗ trợ Live Demo, GitHub Repo URL, tài liệu PDF và gắn tags công nghệ.",
                "afternoon_res": "Xây dựng Module Certificates.tsx lưu trữ chứng chỉ, tính năng đánh dấu nổi bật (is_featured), kéo-thả upload file và In-App Document Reader xem trước PDF nội tuyến.",
                "exp": "Gom việc phát triển các module hồ sơ liên quan vào một ngày giúp tái sử dụng component modal và đồng bộ trải nghiệm người dùng."
            },
            {
                "title": "Tuần: 2\nThứ:      4                Ngày: 23/09/2026",
                "task": "Xây dựng Canvas WYSIWYG chuẩn A4 & Bộ đệm lưu trữ hai lớp (Cloud + LocalStorage).",
                "morning_res": "Thiết kế InteractiveCVCanvas.tsx chuẩn khổ A4 Portrait (96 DPI, 1122.5px); phát triển cơ chế chỉnh sửa inline trên từng dòng text, cập nhật state tức thì.",
                "afternoon_res": "Xây dựng cơ chế lưu trữ hai lớp: cvService.ts tự động sync lên Supabase và LocalStorage Fallback lưu đệm tạm thời chống mất dữ liệu khi rớt mạng.",
                "exp": "Cố định tỷ lệ canvas theo đúng chuẩn in ấn A4 giúp loại bỏ hoàn toàn tình trạng sai lệch giữa màn hình và file PDF khi xuất ra."
            },
            {
                "title": "Tuần: 2\nThứ:      5                Ngày: 24/09/2026",
                "task": "Xây dựng Trụ Cột Khớp Nối Kỹ Năng (Evidence-Based Matching) & Bộ Lọc Ứng Viên Đa Chiều.",
                "morning_res": "Phát triển thuật toán Match Score (0-100%) đối chiếu kỹ năng sinh viên với JD; thiết kế thẻ ứng viên hiển thị huy hiệu xếp hạng và MatchDetailModal.tsx phân tích sâu độ khớp.",
                "afternoon_res": "Xây dựng bộ lọc ứng viên đa chiều (vị trí Frontend/Backend/DevOps, điểm match tối thiểu, tech stack bắt buộc); tối ưu hóa câu truy vấn dưới 100ms.",
                "exp": "Minh bạch hóa lý do đề xuất kỹ năng giúp nhà tuyển dụng tin tưởng và rút ngắn 70% thời gian sàng lọc hồ sơ ban đầu."
            },
            {
                "title": "Tuần: 2\nThứ:      6                Ngày: 25/09/2026",
                "task": "Tích hợp AI Skill Coach gợi ý kỹ năng theo vị trí & Tối ưu hóa UI/UX Canvas.",
                "morning_res": "Xây dựng tính năng AI Skill Coach gợi ý từ khóa kỹ thuật theo vị trí tuyển dụng, đối soát với từ điển công nghệ và hỗ trợ thêm vào CV 1-click.",
                "afternoon_res": "Tối ưu hóa UI/UX toàn bộ Canvas, xử lý responsive màn hình từ 13 đến 27 inch, ngăn chặn hiện tượng giật layout khi nhập văn bản dài.",
                "exp": "Gợi ý từ khóa trúng đích giúp CV vượt qua các bộ lọc tự động và tạo ấn tượng mạnh với nhà tuyển dụng."
            },
            {
                "title": "Tuần: 2\nThứ:      7                Ngày: 26/09/2026",
                "task": "Rà soát toàn diện trải nghiệm người dùng Phase 1 & Viết Unit Test nền tảng.",
                "morning_res": "Viết 5 test suites đầu tiên cho cvService, projectService, matchService; kiểm tra toàn bộ luồng tạo đồ án, lưu CV và đọc file tài liệu.",
                "afternoon_res": "Rà soát console warning, tối ưu cấu trúc DOM, kiểm tra tính tương thích TypeScript và tổng kết cột mốc phát triển tuần 2.",
                "exp": "Viết test sớm giúp tự tin mở rộng tính năng và phát hiện ngay các lỗi vỡ layout hoặc hỏng liên kết."
            }
        ]
    },

    # TUẦN 3: 28/09/2026 – 03/10/2026 (6 ngày)
    {
        "week_num": 3,
        "date_range": "28/09/2026    - 03/10/2026",
        "days": [
            {
                "title": "Tuần: 3\nThứ:      2                Ngày: 28/09/2026",
                "task": "Họp Review kiến trúc, đánh giá hiệu năng & Thống nhất chiến lược Lean MVP.",
                "morning_res": "Phân tích tài nguyên hệ thống và độ trễ phản hồi; nhận định các tính năng phụ (chatbot riêng, trắc nghiệm tính cách) đang làm phình to codebase mà không mang lại giá trị thực tế.",
                "afternoon_res": "Họp kỹ thuật với Tech Lead, thống nhất nguyên tắc Lean MVP: Kiên quyết cắt bỏ các module rườm rà để tập trung 100% vào giá trị cốt lõi là đưa đồ án thực chiến vào CV.",
                "exp": "Dũng cảm loại bỏ những tính năng rườm rà là bước ngoặt quan trọng giúp dự án phát triển đúng hướng và tiết kiệm tài nguyên."
            },
            {
                "title": "Tuần: 3\nThứ:      3                Ngày: 29/09/2026",
                "task": "Cắt bỏ Microservice Python Chatbot & Chuyển dịch toàn bộ logic sang TypeScript thuần.",
                "morning_res": "Xóa bỏ thư mục chatbot_service/ (Python FastAPI); thiết kế lại thuật toán trích xuất từ khóa kỹ thuật chạy trực tiếp trên TypeScript phía client.",
                "afternoon_res": "Chuyển đổi các prompt xử lý kỹ năng sang OpenAI/Gemini SDK nhẹ nhàng trên frontend; loại bỏ hoàn toàn container Python, giảm 400MB RAM server.",
                "exp": "Sử dụng đồng nhất một ngôn ngữ TypeScript từ đầu đến cuối giúp giảm độ phức tạp vận hành và tăng tốc độ phát triển."
            },
            {
                "title": "Tuần: 3\nThứ:      4                Ngày: 30/09/2026",
                "task": "Loại bỏ tính năng Xác thực Giảng viên (Teacher Verification) & Tái định vị Evidence-Based.",
                "morning_res": "Xóa bỏ cột is_verified, TeacherReviewController và các màn hình duyệt đồ án của giảng viên do gây tắc nghẽn quy trình thực tế.",
                "afternoon_res": "Thiết kế lại cơ chế chứng thực bằng bằng chứng thực tế: Bắt buộc gắn link GitHub Repo, Live Demo URL hoặc mã QR mở sản phẩm trực tiếp.",
                "exp": "Dữ liệu thực chứng (mã nguồn, sản phẩm chạy thật) có sức thuyết phục nhà tuyển dụng cao hơn nhiều so với dấu duyệt lý thuyết."
            },
            {
                "title": "Tuần: 3\nThứ:      5                Ngày: 01/10/2026",
                "task": "Cắt bỏ Khảo sát MBTI & Chatbot phỏng vấn kéo dài, dồn lực vào lõi CV.",
                "morning_res": "Loại bỏ tính năng trắc nghiệm tính cách MBTI và chatbot giao tiếp đa bước; giải phóng 8 bảng CSDL dư thừa trong Supabase.",
                "afternoon_res": "Dồn toàn bộ tài nguyên vào tối ưu tốc độ render của InteractiveCVCanvas và luồng quản lý đồ án chuyên sâu.",
                "exp": "Tập trung tuyệt đối vào tính năng người dùng thực sự cần giúp sản phẩm đạt độ chín nhanh hơn gấp nhiều lần."
            },
            {
                "title": "Tuần: 3\nThứ:      6                Ngày: 02/10/2026",
                "task": "Refactor toàn diện hệ thống Routing & Tinh gọn Component Tree.",
                "morning_res": "Tái cấu trúc file AppRouter.tsx, loại bỏ 12 routes thừa sau đợt cắt giảm; phân nhóm routes thành 3 phân hệ rõ ràng: /builder, /projects, /matching.",
                "afternoon_res": "Tách nhỏ các component nguyên khối thành các UI components tái sử dụng (atoms/molecules); giảm 35% dung lượng bundle build.",
                "exp": "Cấu trúc định tuyến rõ ràng và component phân cấp chuẩn mực giúp codebase dễ bảo trì và dễ dàng onboarding thành viên mới."
            },
            {
                "title": "Tuần: 3\nThứ:      7                Ngày: 03/10/2026",
                "task": "Rà soát độ ổn định hệ thống sau tái cấu trúc (Lean Refactoring) & Cập nhật tài liệu.",
                "morning_res": "Chạy kiểm thử hồi quy toàn bộ hệ thống sau đợt cắt giảm lớn; xác nhận 100% chức năng cốt lõi hoạt động mượt mà không lỗi console.",
                "afternoon_res": "Cập nhật lại tài liệu kiến trúc Architecture Overview, ghi nhận các quyết định cắt giảm (ADR - Architecture Decision Records) và tổng kết tuần 3.",
                "exp": "Tài liệu hóa kịp thời các quyết định cắt giảm kiến trúc giúp toàn đội ngũ hiểu rõ lý do đằng sau mỗi thay đổi mã nguồn."
            }
        ]
    },

    # TUẦN 4: 05/10/2026 – 10/10/2026 (6 ngày)
    {
        "week_num": 4,
        "date_range": "05/10/2026    - 10/10/2026",
        "days": [
            {
                "title": "Tuần: 4\nThứ:      2                Ngày: 05/10/2026",
                "task": "Xây dựng Trụ Cột Đề Xuất Đồ Án (Project Recommendation Pillar).",
                "morning_res": "Phát triển thuật toán ProjectRecommenderService.ts: phân tích khoảng trống kỹ năng trong CV và đề xuất 3 đồ án mẫu sát thực tế.",
                "afternoon_res": "Thiết kế component ProjectSuggestionCard.tsx hiển thị gợi ý đồ án kèm kiến trúc tham khảo và bộ công nghệ đề xuất.",
                "exp": "Gợi ý đồ án đúng điểm yếu trong hồ sơ giúp sinh viên có lộ trình học tập và bổ sung kinh nghiệm chính xác."
            },
            {
                "title": "Tuần: 4\nThứ:      3                Ngày: 06/10/2026",
                "task": "Xây dựng Module Báo Cáo Đánh Giá CV Toàn Diện (CV Assessment Engine).",
                "morning_res": "Phát triển engine chấm điểm CV theo 4 tiêu chí chuẩn công nghiệp: Tỷ lệ tác động định lượng, độ sâu kỹ thuật, tính xác thực đồ án và tính súc tích.",
                "afternoon_res": "Thiết kế giao diện CVScoreCardModal.tsx hiển thị radar chart trực quan và danh sách các lỗi nghiêm trọng cần sửa ngay.",
                "exp": "Chấm điểm minh bạch theo tiêu chí rõ ràng giúp sinh viên biết chính xác CV của mình đang yếu ở điểm nào để khắc phục."
            },
            {
                "title": "Tuần: 4\nThứ:      4                Ngày: 07/10/2026",
                "task": "Thiết lập Bộ Tiêu Chí Khảo Nghiệm Thực Tế & Thiết Kế Form Đánh Giá Ứng Viên.",
                "morning_res": "Xây dựng bộ câu hỏi khảo sát dành cho 2 nhóm đối tượng: Nhà tuyển dụng (độ tin cậy của đồ án) và Sinh viên (tốc độ tạo CV).",
                "afternoon_res": "Tích hợp Google Form khảo sát trực tiếp vào ứng dụng với feedback widget nổi bật tại góc màn hình.",
                "exp": "Thu thập phản hồi thực tế từ người dùng ngay trong ứng dụng mang lại dữ liệu quý giá hơn nhiều so với khảo sát gián tiếp."
            },
            {
                "title": "Tuần: 4\nThứ:      5                Ngày: 08/10/2026",
                "task": "Tích hợp In-App Document Reader & Tối ưu hóa Preview Tài Liệu Đồ Án.",
                "morning_res": "Phát triển component InAppDocumentReader.tsx sử dụng PDF.js hỗ trợ xem trước báo cáo đồ án ngay trong modal không cần tải về máy.",
                "afternoon_res": "Tối ưu hóa bộ nhớ khi render file PDF lớn, bổ sung công cụ phóng to/thu nhỏ, xoay trang và chuyển trang mượt mà.",
                "exp": "Xem trước tài liệu trực tiếp trong trình duyệt giúp nhà tuyển dụng tiết kiệm thời gian và giữ chân họ ở lại nền tảng lâu hơn."
            },
            {
                "title": "Tuần: 4\nThứ:      6                Ngày: 09/10/2026",
                "task": "Nâng cấp Thuật Toán Khớp Nối Tuyển Dụng & Đề Xuất Ứng Viên Theo Trọng Số.",
                "morning_res": "Cải tiến thuật toán matching: bổ sung trọng số ưu tiên cho đồ án có Live Demo (x1.5) và GitHub Repo có commits đều đặn (x1.3).",
                "afternoon_res": "Cập nhật giao diện TalentPoolView.tsx cho phép nhà tuyển dụng lọc ứng viên theo loại bằng chứng thực tế.",
                "exp": "Đưa trọng số bằng chứng thực tế vào thuật toán giúp tôn vinh những sinh viên thực học, thực làm."
            },
            {
                "title": "Tuần: 4\nThứ:      7                Ngày: 10/10/2026",
                "task": "Đánh giá Tổng kết Giai đoạn 1 & Chuẩn bị Kế hoạch Hiện thực hóa Kiến trúc ADR.",
                "morning_res": "Tổng hợp kết quả khảo nghiệm sơ bộ: 92% sinh viên đánh giá việc kéo đồ án vào CV nhanh hơn cách viết truyền thống.",
                "afternoon_res": "Họp kỹ thuật xác định các điểm nghẽn kiến trúc còn tồn đọng: dữ liệu đồ án giữa Master Profile và CV chưa có cơ chế đồng bộ hai chiều linh hoạt.",
                "exp": "Nhìn nhận thẳng thắn các hạn chế kỹ thuật sau mỗi giai đoạn là tiền đề vững chắc để xây dựng các giải pháp kiến trúc đột phá."
            }
        ]
    },

    # TUẦN 5: 12/10/2026 – 16/10/2026 (5 ngày - TỪ TUẦN NÀY CHỈ LÀM THỨ 2 ĐẾN THỨ 6)
    {
        "week_num": 5,
        "date_range": "12/10/2026    - 16/10/2026",
        "days": [
            {
                "title": "Tuần: 5\nThứ:      2                Ngày: 12/10/2026",
                "task": "Ban hành Kiến trúc ADR 0001: Dự Án Làm Trung Tâm (Project-Driven CV Architecture).",
                "morning_res": "Nghiên cứu nguyên lý Domain-Driven Design; phân tích sự khác biệt giữa Dự án Gốc (Master Project) và Thực thể Dự án trong CV (CV Project Instance).",
                "afternoon_res": "Soạn thảo và ban hành chính thức ADR 0001: Xác lập quy chuẩn kiến trúc lấy dự án làm trung tâm, chia tách thành 6 Tracer-Bullet Tickets rõ ràng.",
                "exp": "Ban hành quyết định kiến trúc (ADR) chi tiết trước khi code giúp cả nhóm đồng thuận tuyệt đối và tránh xung đột mã nguồn."
            },
            {
                "title": "Tuần: 5\nThứ:      3                Ngày: 13/10/2026",
                "task": "Triển khai Ticket 01 & 02: Tách biệt Master Project / CV Instance & Đồng bộ Ngược (Reverse Sync).",
                "morning_res": "Cập nhật lược đồ CSDL: thêm bảng cv_project_instances; phát triển cơ chế sao chép độc lập dự án vào CV mà không ảnh hưởng Master Profile.",
                "afternoon_res": "Xây dựng tính năng Reverse Sync: cho phép sinh viên đồng bộ các chỉnh sửa tâm huyết từ trong CV ngược về kho Master Project chỉ với 1 click.",
                "exp": "Cơ chế đồng bộ hai chiều linh hoạt vừa bảo toàn dữ liệu gốc, vừa cho phép cá nhân hóa dự án theo từng vị trí ứng tuyển."
            },
            {
                "title": "Tuần: 5\nThứ:      4                Ngày: 14/10/2026",
                "task": "Triển khai Ticket 03 & 04: Đóng Góp Có Phạm Vi (Scoped Contribution) & Khớp Nối Đồ Án (Project Fit).",
                "morning_res": "Phát triển tính năng Scoped Contribution: phân định rạch ròi vai trò đồ án (Cá nhân vs Đồ án nhóm), làm nổi bật trách nhiệm và đóng góp cụ thể của sinh viên.",
                "afternoon_res": "Xây dựng Project Fit Explainer: Thuật toán AI phân tích độ tương thích giữa từng đồ án với JD tuyển dụng, hiển thị tỷ lệ % kèm lý do minh bạch.",
                "exp": "Làm rõ vai trò trong đồ án nhóm giúp nhà tuyển dụng đánh giá chính xác năng lực cá nhân của ứng viên, loại bỏ nghi ngờ làm chung."
            },
            {
                "title": "Tuần: 5\nThứ:      5                Ngày: 15/10/2026",
                "task": "Triển khai Ticket 05 & 06: Kiểm Soát Khổ Trang (Page-Budget Guard) & Bằng Chứng QR (Evidence Showcase).",
                "morning_res": "Xây dựng tính năng Page-Budget Guard: Đo lường độ dài nội dung theo thời gian thực trên Canvas A4; tích hợp nút 1-Click Auto-Condense tự động co dòng.",
                "afternoon_res": "Phát triển Evidence Showcase: Tự động tạo mã QR động gắn vào góc CV; nhà tuyển dụng quét mã sẽ mở ngay kho demo sản phẩm và mã nguồn thực tế.",
                "exp": "Bảo đảm CV vừa khít 1 trang A4 và có mã QR dẫn tới sản phẩm thật tạo nên sự chỉn chu tuyệt đối cho hồ sơ ứng viên."
            },
            {
                "title": "Tuần: 5\nThứ:      6                Ngày: 16/10/2026",
                "task": "Nghiệm thu toàn bộ 6 Tracer-Bullet Tickets & Kiểm thử Tích hợp Chuỗi Project-Driven CV.",
                "morning_res": "Viết 8 bộ kiểm thử tích hợp kiểm tra toàn trình: Tạo đồ án gốc -> Kéo vào CV -> Scoped Contribution -> Khớp JD -> Co trang A4 -> Quét QR.",
                "afternoon_res": "Kiểm tra build production, tối ưu hóa CSS print media queries cho file PDF xuất xưởng; hoàn tất nghiệm thu toàn diện ADR 0001.",
                "exp": "Triển khai theo phương pháp Tracer-Bullet giúp từng tính năng liên kết chặt chẽ với nhau và kiểm chứng được giá trị thực tế ngay khi hoàn thành."
            }
        ]
    },

    # TUẦN 6: 19/10/2026 – 23/10/2026 (5 ngày)
    {
        "week_num": 6,
        "date_range": "19/10/2026    - 23/10/2026",
        "days": [
            {
                "title": "Tuần: 6\nThứ:      2                Ngày: 19/10/2026",
                "task": "Ban hành ADR 0002 & Xây dựng Khung Thuyết Phục Ứng Tuyển (Contextual Application Pitch).",
                "morning_res": "Nghiên cứu tâm lý nhà tuyển dụng khi đọc CV; ban hành ADR 0002: Bổ sung phần tóm tắt lý do ứng tuyển ngữ cảnh (Pitch) gắn liền với đồ án nổi bật nhất.",
                "afternoon_res": "Phát triển component ContextualPitchEditor.tsx cho phép sinh viên viết hoặc dùng AI sinh đoạn mở đầu ngắn gọn (3-4 câu) gây ấn tượng mạnh.",
                "exp": "Một đoạn Pitch ngắn gọn nhưng nêu bật được đồ án thực chiến liên quan trực tiếp đến công ty sẽ tạo tỷ lệ phản hồi phỏng vấn vượt trội."
            },
            {
                "title": "Tuần: 6\nThứ:      3                Ngày: 20/10/2026",
                "task": "Xây dựng Module Huấn Luyện Bảo Vệ Đồ Án (Project Defense Briefing).",
                "morning_res": "Thiết kế engine mô phỏng các câu hỏi chất vấn hóc búa từ Tech Lead: 'Tại sao chọn Supabase thay vì MongoDB?', 'Xử lý race condition thế nào?'.",
                "afternoon_res": "Phát triển giao diện ProjectDefenseModal.tsx cung cấp dàn ý trả lời theo cấu trúc STAR và các điểm kỹ thuật cần bảo vệ.",
                "exp": "Chuẩn bị trước câu trả lời cho các quyết định kỹ thuật giúp sinh viên tự tin và bản lĩnh trong vòng phỏng vấn chuyên sâu."
            },
            {
                "title": "Tuần: 6\nThứ:      4                Ngày: 21/10/2026",
                "task": "Xây dựng Bộ Phòng Thủ Kỹ Thuật (Anti-Hallucination & STAR Diff Review).",
                "morning_res": "Thiết lập cơ chế kiểm soát nghiêm ngặt AI: ngăn chặn hoàn toàn việc AI tự ý bịa đặt số liệu (Zero-Tolerance Hallucination) khi viết lại đạn điểm.",
                "afternoon_res": "Phát triển component STARDiffReviewModal.tsx: Hiển thị giao diện so sánh trước/sau (Diff) trực quan, buộc người dùng phải xác nhận từng thay đổi.",
                "exp": "Minh bạch hóa các đề xuất của AI và trao quyền kiểm soát cuối cùng cho người dùng là chìa khóa để tạo ra những CV trung thực, chất lượng."
            },
            {
                "title": "Tuần: 6\nThứ:      5                Ngày: 22/10/2026",
                "task": "Xây dựng Wizard Hướng Dẫn Viết Đạn Điểm Chuẩn STAR (STAR Bullet Wizard).",
                "morning_res": "Thiết kế giao diện Wizard 4 bước: Tình huống (Situation) -> Nhiệm vụ (Task) -> Hành động kỹ thuật (Action) -> Kết quả định lượng (Result).",
                "afternoon_res": "Tích hợp tính năng tự động ghép nối 4 thành phần thành 1 câu đạn điểm hoàn chỉnh có động từ hành động mạnh và số liệu % cụ thể.",
                "exp": "Chia nhỏ cấu trúc câu theo từng bước giúp sinh viên dễ dàng định hình và viết ra những câu mô tả kinh nghiệm chuẩn quốc tế."
            },
            {
                "title": "Tuần: 6\nThứ:      6                Ngày: 23/10/2026",
                "task": "Tối ưu hóa Trải nghiệm Soạn thảo & Viết Unit Test cho Bộ Wizard STAR.",
                "morning_res": "Viết 6 test suites kiểm tra logic ghép câu STAR, kiểm tra các trường hợp chuỗi rỗng và xử lý ký tự đặc biệt.",
                "afternoon_res": "Tối ưu hiệu năng render của modal, bổ sung phím tắt (Ctrl+Enter để lưu, Esc để đóng) tăng tốc độ thao tác của người dùng.",
                "exp": "Bổ sung các phím tắt tiện ích mang lại trải nghiệm phần mềm mượt mà, chuyên nghiệp cho người dùng thường xuyên."
            }
        ]
    },

    # TUẦN 7: 26/10/2026 – 30/10/2026 (5 ngày)
    {
        "week_num": 7,
        "date_range": "26/10/2026    - 30/10/2026",
        "days": [
            {
                "title": "Tuần: 7\nThứ:      2                Ngày: 26/10/2026",
                "task": "Xây dựng Mô Phỏng Bản Đồ Nhiệt Quét CV (ATS Eye-View Heatmap).",
                "morning_res": "Nghiên cứu hành vi đọc quét CV của nhà tuyển dụng (mô hình chữ F - F-pattern scan); thiết kế thuật toán tính toán mật độ thị giác.",
                "afternoon_res": "Phát triển component ATSEyeViewHeatmap.tsx: Phủ lớp bản đồ nhiệt trực quan lên Canvas A4, cảnh báo các vùng nội dung quan trọng bị khuất tầm nhìn.",
                "exp": "Bản đồ nhiệt trực quan giúp sinh viên biết cách bố trí các thông tin đắt giá nhất vào đúng điểm vàng thị giác của nhà tuyển dụng."
            },
            {
                "title": "Tuần: 7\nThứ:      3                Ngày: 27/10/2026",
                "task": "Xây dựng Phòng Phỏng Vấn Áp Lực Cao (Interview War Room).",
                "morning_res": "Thiết kế giao diện InterviewWarRoom.tsx với đồng hồ đếm ngược áp lực thời gian (90 giây cho mỗi câu hỏi phỏng vấn kỹ thuật).",
                "afternoon_res": "Tích hợp hệ thống ghi âm giọng nói qua Web Speech API và tự động chuyển thành văn bản để đối chiếu với từ khóa chuyên môn.",
                "exp": "Tập luyện trả lời dưới áp lực thời gian giúp sinh viên rèn luyện tư duy phản xạ nhanh và sự mạch lạc khi giao tiếp."
            },
            {
                "title": "Tuần: 7\nThứ:      4                Ngày: 28/10/2026",
                "task": "Xây dựng Danh Thiếp Kỹ Thuật Số Sinh Viên (Digital Business Card - /p/:slug).",
                "morning_res": "Thiết kế trang web cá nhân rút gọn siêu nhẹ (/p/:slug) tối ưu hóa cho thiết bị di động, hiển thị ảnh đại diện, chức danh và top 3 đồ án chiến lược.",
                "afternoon_res": "Tích hợp tính năng Lưu danh bạ điện thoại (.vcf file) và mã QR chia sẻ nhanh trong các ngày hội việc làm và giao lưu doanh nghiệp.",
                "exp": "Một trang danh thiếp số hiện đại trên điện thoại giúp sinh viên nổi bật ngay lập tức khi kết nối với nhà tuyển dụng tại sự kiện."
            },
            {
                "title": "Tuần: 7\nThứ:      5                Ngày: 29/10/2026",
                "task": "Tích hợp Phân Tích Chẩn Đoán Cấu Trúc Câu (STAR Diagnostic Engine).",
                "morning_res": "Phát triển bộ phân tích cú pháp câu: tự động nhận diện động từ hành động (Action Verbs), công nghệ sử dụng và số liệu định lượng (Metrics).",
                "afternoon_res": "Hiển thị các chỉ báo trực quan (Badges: Thiếu số liệu, Câu quá dài, Động từ yếu) ngay bên cạnh từng dòng text trên Canvas CV.",
                "exp": "Chỉ ra lỗi sai cụ thể ngay tại nơi soạn thảo giúp người dùng sửa chữa dễ dàng mà không cần đọc tài liệu hướng dẫn dài dòng."
            },
            {
                "title": "Tuần: 7\nThứ:      6                Ngày: 30/10/2026",
                "task": "Tối ưu hóa Hiệu Năng Bản Đồ Nhiệt & Kiểm thử Tải Trang Di Động.",
                "morning_res": "Sử dụng HTML5 Canvas để vẽ Heatmap thay vì hàng trăm thẻ div DOM; giảm thời gian render từ 250ms xuống dưới 16ms (đạt 60 FPS mượt mà).",
                "afternoon_res": "Kiểm thử trải nghiệm trên các dòng điện thoại phổ biến (iPhone, Samsung); tinh chỉnh responsive danh thiếp số hiển thị hoàn hảo.",
                "exp": "Tối ưu hóa hiệu năng render đồ họa bằng Canvas giúp ứng dụng chạy mượt mà ngay cả trên các thiết bị cấu hình khiêm tốn."
            }
        ]
    },

    # TUẦN 8: 02/11/2026 – 06/11/2026 (5 ngày)
    {
        "week_num": 8,
        "date_range": "02/11/2026    - 06/11/2026",
        "days": [
            {
                "title": "Tuần: 8\nThứ:      2                Ngày: 02/11/2026",
                "task": "Xây dựng Application Tracker dạng bảng Kanban & Cơ chế kéo thả an toàn.",
                "morning_res": "Thiết kế luồng quản lý tiến trình ứng tuyển 5 cột: Wishlist -> Applied -> Interviewing -> Offer -> Rejected; xây dựng component ApplicationKanbanBoard.tsx.",
                "afternoon_res": "Viết hook usePipelineDragDrop.ts hỗ trợ kéo thả thẻ mượt mà, đồng bộ state tức thì lên CSDL Supabase và tự động rollback trạng thái an toàn nếu mất kết nối mạng.",
                "exp": "Giao diện Kanban trực quan giúp sinh viên theo dõi chính xác từng giai đoạn ứng tuyển và không bao giờ bỏ lỡ lịch hẹn phỏng vấn."
            },
            {
                "title": "Tuần: 8\nThứ:      3                Ngày: 03/11/2026",
                "task": "Tích hợp AI Cover Letter, Email Generator & Cổng Tuyển Dụng Đảo Ngược (Reverse Recruiting).",
                "morning_res": "Xây dựng modal CoverLetterGeneratorModal.tsx: Tự động trích xuất thông tin công ty và vị trí từ thẻ Kanban để may đo nội dung thư ứng tuyển và email phỏng vấn 1-click.",
                "afternoon_res": "Xây dựng Reverse Recruiting Hub: Cung cấp giao diện Public Talent Pool cho nhà tuyển dụng chủ động duyệt kho đồ án sinh viên với tính năng ẩn danh (Blind Screening).",
                "exp": "Tuyển dụng đảo ngược giúp những sinh viên có năng lực thực chất được nhà tuyển dụng săn đón chủ động thay vì nộp đơn thụ động."
            },
            {
                "title": "Tuần: 8\nThứ:      4                Ngày: 04/11/2026",
                "task": "Hoàn thiện Cơ Chế Phân Quyền RBAC, Bảo Mật Hồ Sơ Ứng Viên & Bộ Chuyển Vai Trò 1-Click.",
                "morning_res": "Cấu hình Row Level Security (RLS) nâng cao cho các bảng liên quan đến Application Tracker; xây dựng CandidatePrivacyModal.tsx với toggle Open to Work và Blacklist công ty chỉ định.",
                "afternoon_res": "Xây dựng bộ chuyển đổi vai trò (Role Switcher) thông minh trên Header và Avatar, cho phép chuyển đổi tức thì giữa giao diện Sinh viên và Nhà tuyển dụng mà không cần đăng xuất.",
                "exp": "Bảo vệ quyền riêng tư ứng viên và tạo sự thuận tiện khi kiểm thử đa vai trò là yếu tố sống còn cho một nền tảng tuyển dụng chuyên nghiệp."
            },
            {
                "title": "Tuần: 8\nThứ:      5                Ngày: 05/11/2026",
                "task": "Phát triển bộ tính năng Tuyển dụng & Khớp nối thông minh: Xác thực MST, Smart Job Studio & Smart CV Parser.",
                "morning_res": "Tích hợp API tra cứu mã số thuế doanh nghiệp (MST), cấp Tích Xanh chống mạo danh HR; phát triển Smart Job Studio tự động bóc tách kỹ năng từ JD và thuật toán Instant Candidate Matching.",
                "afternoon_res": "Xây dựng hệ thống Dual-Badge thông minh (Demo-Ready & Verified) cho đồ án; phát triển Smart CV Parser tự động bóc tách CV tải lên để điền Master Profile; xây dựng Multi-Theme PDF Styler tùy biến xuất CV chuẩn A4.",
                "exp": "Tự động hóa bóc tách kỹ năng từ cả hai đầu (JD và CV) cùng cơ chế xác thực kép (MST công ty & Demo-Ready đồ án) giúp tối đa hóa tính minh bạch và độ tin cậy của nền tảng."
            },
            {
                "title": "Tuần: 8\nThứ:      6                Ngày: 06/11/2026",
                "task": "Viết Unit Test & Kiểm thử tích hợp toàn diện cho bộ tính năng mới (Job Studio, CV Parser, PDF Styler).",
                "morning_res": "Viết bộ kiểm thử đơn vị cho taxVerificationService.test.ts, jobStudioService.test.ts, cvParserService.test.ts, pdfStylerService.test.ts; nâng test coverage lên trên 90% cho các dịch vụ cốt lõi.",
                "afternoon_res": "Kiểm thử tích hợp luồng toàn trình: HR xác thực MST đăng tin -> sinh viên bóc tách CV tự động -> xuất bản CV PDF đa theme; kiểm tra npm run build đóng gói sạch sẽ không lỗi TypeScript.",
                "exp": "Dành ngày thứ Sáu để hoàn thiện toàn bộ test suites và kiểm thử tích hợp sau khi triển khai các tính năng lớn giúp hệ thống giữ vững tính ổn định cao."
            }
        ]
    },

    # TUẦN 9: 09/11/2026 – 13/11/2026 (5 ngày)
    {
        "week_num": 9,
        "date_range": "09/11/2026    - 13/11/2026",
        "days": [
            {
                "title": "Tuần: 9\nThứ:      2                Ngày: 09/11/2026",
                "task": "Xây dựng Cổng Nhận Offer Công Khai, Xuất Hồ Sơ Ứng Viên & Mạng Xã Hội Nghề Nghiệp (Community Feed).",
                "morning_res": "Phát triển PublicOfferPortal.tsx cho phép ứng viên nhận và phản hồi offer trực tuyến; xây dựng tính năng xuất hồ sơ tổng hợp Executive Dossier Export chuẩn in ấn cho doanh nghiệp.",
                "afternoon_res": "Khởi tạo mạng xã hội nghề nghiệp sinh viên (/feed): Xây dựng SocialSidebar, CreatePostBox.tsx, FeedControlCard.tsx và PostCard.tsx chia sẻ thành tựu dự án và cơ hội tuyển dụng; fix CI test runner Node 22.",
                "exp": "Kết hợp tính năng tuyển dụng với mạng xã hội nghề nghiệp tạo ra hiệu ứng lan tỏa mạnh mẽ và giữ chân người dùng tương tác hàng ngày."
            },
            {
                "title": "Tuần: 9\nThứ:      3                Ngày: 10/11/2026",
                "task": "Thiết kế Landing Page 3D Tương Tác (3D WebGL Crystal Hero & 3D Tilt Card) & Tinh chỉnh Feed.",
                "morning_res": "Tái thiết kế trang chủ HomePage.tsx với hiệu ứng 3D WebGL Crystal Hero và component Interactive3DTiltCard.tsx tạo hiệu ứng nghiêng 3D chân thực khi rê chuột vào thẻ CV đồ án.",
                "afternoon_res": "Tinh gọn giao diện Community Feed thành bố cục 2 cột sạch sẽ; xây dựng modal AuthRequiredModal.tsx bật popup yêu cầu đăng nhập khi khách vãng lai ứng tuyển nhanh từ bài đăng.",
                "exp": "Giao diện Landing Page có hiệu ứng tương tác 3D mượt mà nâng tầm hình ảnh chuyên nghiệp của sản phẩm và tạo ấn tượng thị giác đột phá cho nhà tuyển dụng."
            },
            {
                "title": "Tuần: 9\nThứ:      4                Ngày: 11/11/2026",
                "task": "Chuẩn hóa hệ thống sổ nhật ký thực tập BM01b, Tối ưu hóa Caching Đa Tầng (Redis + IndexedDB) & Rà soát hiệu năng.",
                "morning_res": "Chuẩn hóa cấu trúc Sổ nhật ký thực tập BM01b và nhật ký dự án bám sát tiến độ thực tế (vibe coding); rà soát typography, giao diện và dọn sạch các route thừa.",
                "afternoon_res": "Cấu hình cơ chế Caching đa tầng (Redis cache API + IndexedDB phía client), kiểm thử tải trang nhanh tức thì (< 50ms) và chạy kiểm thử tự động toàn bộ 15 test suites bảo đảm chất lượng mã nguồn ổn định.",
                "exp": "Thường xuyên rà soát, đồng bộ tài liệu và tối ưu hóa hệ thống đệm dữ liệu (Caching) giúp codebase luôn ngăn nắp, tốc độ phản hồi cao và sẵn sàng cho các cột mốc phát triển tiếp theo."
            },
            {
                "title": "Tuần: 9\nThứ:      5                Ngày: 12/11/2026",
                "task": "Cập nhật hiển thị tên tài khoản, tích hợp ảnh đại diện Google OAuth và cơ chế tự động chuyển hướng đăng nhập.",
                "morning_res": "Cập nhật khu vực đăng nhập tài khoản trên HeaderBar: hiển thị tên người dùng (userDisplayName) lấy từ Google full_name/name/email prefix, tích hợp avatar Google OAuth trên thanh điều hướng và menu xổ xuống Profile; đồng bộ tên và ảnh đại diện vào Dashboard và MyProfile; bổ sung tự động chuyển hướng (auto-redirect) tại Register.tsx khi tài khoản đã xác thực.",
                "afternoon_res": "Kiểm thử hồi quy toàn diện luồng xác thực và hiển thị định danh (Auth Flow Regression Test): kiểm tra tính đồng bộ của tên hiển thị, avatar và quyền hạn trên cả giao diện desktop lẫn mobile, khắc phục triệt để hiện tượng vỡ ảnh hoặc hiển thị nhãn mặc định.",
                "exp": "Cá nhân hóa giao diện bằng cách hiển thị chuẩn xác tên người dùng và ảnh đại diện Google OAuth ngay tại khu vực đăng nhập giúp tăng tính thân thiện, tin cậy và hoàn thiện trải nghiệm người dùng."
            },
            {
                "title": "Tuần: 9\nThứ:      6                Ngày: 13/11/2026",
                "task": "Thiết kế kiến trúc giám sát mạng thời gian thực & Nghiên cứu mô hình Spec-Driven Development (SDD).",
                "morning_res": "Nghiên cứu phương pháp luận Spec-Driven Development (chuỗi phối hợp PO -> BA -> Dev -> Tester -> CI/CD); phân tích bài toán mất kết nối mạng và độ trễ Server-Sent Events (SSE) khi người dùng di chuyển mạng yếu.",
                "afternoon_res": "Thiết kế đặc tả kỹ thuật và mô hình dữ liệu cho [TASK-027] Widget Giám sát kết nối tự động Reconnect và Đo độ trễ SSE Network Latency; chuẩn bị bộ tiêu chí kiểm thử nghiệm thu (Acceptance Criteria).",
                "exp": "Áp dụng Spec-Driven Development giúp chuẩn hóa ranh giới kỹ thuật giữa các vai trò, giảm thiểu sai lệch yêu cầu và tăng tốc độ hiện thực hóa tính năng."
            }
        ]
    },

    # TUẦN 10: 16/11/2026 – 20/11/2026 (5 ngày)
    {
        "week_num": 10,
        "date_range": "16/11/2026    - 20/11/2026",
        "days": [
            {
                "title": "Tuần: 10\nThứ:      2                Ngày: 16/11/2026",
                "task": "Triển khai hoàn thiện [TASK-027] Bộ Giám Sát Kết Nối Tự Động Reconnect & Đo Độ Trễ SSE Network.",
                "morning_res": "Xây dựng BoGiamSatKetNoiTuDongReconnectDoDoTreSseNetworkWidget.tsx hiển thị biểu đồ độ trễ SSE thời gian thực, trạng thái kết nối mạng (Online/Offline/Reconnecting) và chỉ số jitter mạng.",
                "afternoon_res": "Viết task-027-bo-giamService.test.ts kiểm thử cơ chế tự động reconnect với Exponential Backoff khi đứt kết nối; tích hợp kiểu dữ liệu task-027-bo-giam.types.ts và hoàn tất CI/CD pipeline cho task.",
                "exp": "Cơ chế Exponential Backoff kết hợp giám sát SSE liên tục giúp ứng dụng tự phục hồi kết nối ổn định mà không gây quá tải cho máy chủ khi mạng chập chờn."
            },
            {
                "title": "Tuần: 10\nThứ:      3                Ngày: 17/11/2026",
                "task": "Kiểm thử hiệu năng tổng thể ProfileHub, đóng gói phiên bản Release & Họp nghiệm thu dự án.",
                "morning_res": "Chạy kiểm thử hồi quy toàn bộ hệ thống ProfileHub (Auth, MyProjects, Canvas WYSIWYG, Evidence Matching, Caching, SSE Monitor); tối ưu kích thước bundle JavaScript và kiểm tra điểm Lighthouse đạt tối ưu (>95).",
                "afternoon_res": "Họp review kỹ thuật với Mentor và Tech Lead công ty Alpaca Solutions; trình bày demo toàn bộ các tính năng đã hoàn thiện; nhận bàn giao nghiệm thu giai đoạn 1 của kỳ thực tập và lắng nghe định hướng cho dự án mới.",
                "exp": "Chuẩn bị checklist kiểm thử toàn diện và dữ liệu demo chỉn chu giúp buổi nghiệm thu diễn ra thuyết phục, nhận được đánh giá cao từ ban lãnh đạo công ty."
            },
            {
                "title": "Tuần: 10\nThứ:      4                Ngày: 18/11/2026",
                "task": "Tiếp nhận định hướng sản phẩm mới từ Công ty: Nghiên cứu Hệ sinh thái Mini-Game NOZVI Game Studio.",
                "morning_res": "Tham gia họp phân công nhiệm vụ mới: Công ty mở rộng mảng Web Game / Casual Puzzle Game phục vụ chiến dịch giữ chân người dùng (Retention & Engagement); tiếp nhận dự án NOZVI Game Studio.",
                "afternoon_res": "Khảo sát các công nghệ làm game 2D đa nền tảng (Godot 4, Phaser 3, PixiJS); so sánh ưu nhược điểm về dung lượng tải trang, độ tương thích mobile web view và khả năng mở rộng game logic bằng TypeScript.",
                "exp": "Chuyển đổi linh hoạt từ Web App sang Game Development giúp mở rộng tư duy thuật toán, quản lý vòng đời game loop và tối ưu hóa tài nguyên đồ họa."
            },
            {
                "title": "Tuần: 10\nThứ:      5                Ngày: 19/11/2026",
                "task": "Thiết lập môi trường phát triển Game, cấu hình Vite + TypeScript & Nghiên cứu kiến trúc Phaser 3.",
                "morning_res": "Cài đặt và cấu hình môi trường lập trình game: Node.js, Vite, TypeScript Strict Mode, Phaser 3 Game Engine; thiết lập cấu trúc thư mục dạng Module (Scenes, Logic, Assets, Audio).",
                "afternoon_res": "Nghiên cứu kiến trúc State Machine trong Phaser 3 (BootScene, PreloadScene, HomeScene, GameScene); xây dựng cơ chế quản lý vòng đời và cơ chế resize màn hình thích ứng (Responsive Aspect Ratio Scaling).",
                "exp": "Chuẩn hóa kiến trúc Scene và cơ chế scale màn hình ngay từ đầu giúp game hiển thị sắc nét trên cả màn hình điện thoại dọc lẫn màn hình máy tính."
            },
            {
                "title": "Tuần: 10\nThứ:      6                Ngày: 20/11/2026",
                "task": "Nghiên cứu chuyên sâu về game & quy trình phát triển Game Ball Sort (NOZVI Ball Sort).",
                "morning_res": "Nghiên cứu cơ chế gameplay cốt lõi của dòng game Ball Sort (phân loại bóng theo màu vào các ống nghiệm, dung tích 4 bóng/ống, luật di chuyển bóng cùng màu hoặc ống trống); phân tích cấu trúc dữ liệu mô phỏng trạng thái bàn cờ (Board State Matrix).",
                "afternoon_res": "Nghiên cứu quy trình và pipeline phát triển game 2D trên web/mobile: xây dựng quy chuẩn asset đồ họa, tối ưu sprite sheet, thiết kế sơ đồ luồng người chơi (Game Flow Diagram) và chuẩn bị đặc tả kỹ thuật cho core solver.",
                "exp": "Nắm vững quy trình phát triển game 2D từ khâu logic toán học đến hiển thị giao diện giúp rút ngắn đáng kể thời gian hiện thực hóa tính năng và tránh sửa đổi cấu trúc dữ liệu sau này."
            }
        ]
    },

    # TUẦN 11: 23/11/2026 – 27/11/2026 (4 ngày - BỎ QUA THỨ BA 24/11; KẾT THÚC HÔM NAY: 27/11/2026)
    {
        "week_num": 11,
        "date_range": "23/11/2026    - 27/11/2026",
        "days": [
            {
                "title": "Tuần: 11\nThứ:      2                Ngày: 23/11/2026",
                "task": "Khảo sát prototype thực nghiệm trên Godot 4 & Xây dựng thuật toán giải đố / tạo màn Ball Sort (GDD & Core Solver).",
                "morning_res": "Soạn thảo tài liệu thiết kế game chi tiết (GDD.md, CODEMAP.md, DECISIONS.md); xây dựng prototype thực nghiệm thuật toán phân loại bóng và kiểm thử bộ tạo màn chơi đảm bảo luôn có lời giải (Solvability Guarantee).",
                "afternoon_res": "Đánh giá trải nghiệm thực tế giữa Godot Web Export và Phaser 3; nhận thấy Phaser 3 cho tốc độ tải trang nhanh vượt trội (< 1 giây), dung lượng nhẹ (< 2MB) và tương thích hoàn hảo với Web Mobile; thống nhất chuyển sang Phaser 3 + TypeScript.",
                "exp": "Làm prototype thử nghiệm nhanh giúp đưa ra quyết định kiến trúc chính xác, loại bỏ rủi ro về thời gian tải trang nặng của engine lớn trên môi trường Web di động."
            },
            # Thứ Ba 24/11/2026 bỏ qua theo đúng ghi chú trong báo cáo của User
            {
                "title": "Tuần: 11\nThứ:      4                Ngày: 25/11/2026",
                "task": "Khởi tạo và xây dựng toàn diện dự án NOZVI Ball Sort (Phaser 3 + TypeScript + Vite) & Core Logic.",
                "morning_res": "Khởi tạo repo NOZVI Ball Sort với Phaser 3 + TypeScript + Vite; xây dựng hoàn chỉnh core gameplay và hệ thống logic: engine.ts (luật chơi, di chuyển bóng), solver.ts (thuật toán giải đố BFS/A*), generator.ts (thuật toán sinh màn chơi ngẫu nhiên đảm bảo có lời giải).",
                "afternoon_res": "Hoàn thiện các module bổ trợ: progression.ts (hệ thống cấp độ và mở khóa), session.ts (quản lý phiên chơi), energy.ts (hệ thống thể lực); hoàn thiện bộ tài liệu kỹ thuật (GDD.md, CODEMAP.md, DECISIONS.md, STATUS.md), tích hợp bộ skin ảnh ban đầu và cấu hình CI/CD GitHub Actions deploy tự động lên GitHub Pages.",
                "exp": "Tách biệt hoàn toàn tầng logic tính toán (Pure TypeScript) khỏi tầng hiển thị (Phaser Renderer) giúp việc viết test, debug và bảo trì engine trở nên cực kỳ thuận tiện và nhanh chóng."
            },
            {
                "title": "Tuần: 11\nThứ:      5                Ngày: 26/11/2026",
                "task": "Xây dựng bộ kiểm thử tự động Core Game (68/68 Test Cases) & Chuẩn hóa tài liệu Đồ họa Chunky Kawaii Vector.",
                "morning_res": "Viết bộ kiểm thử tự động toàn diện cho core game (tests/run_tests.ts) với 68/68 test cases pass 100%: kiểm tra tính hợp lệ của nước đi, trạng thái thắng/thua, thuật toán solver giải quyết mọi cấp độ và kiểm thử chống deadlock.",
                "afternoon_res": "Biên soạn bộ quy chuẩn phong cách đồ họa Chunky Kawaii Vector (art_style_guide_duolingo_chunky_cartoon.md) lấy cảm hứng từ phong cách hoạt hình Duolingo: quy định bảng màu tươi sáng, nét viền đậm (bold outlines), tỷ lệ nhân vật chibi làm nền tảng thiết kế linh vật và vật phẩm đồng bộ.",
                "exp": "Sở hữu bộ test suite tự động 68 test cases và bảng quy chuẩn đồ họa rõ ràng giúp toàn bộ quy trình phát triển từ code đến vẽ asset đi đúng hướng, hạn chế tối đa lỗi hồi quy."
            },
            {
                "title": "Tuần: 11\nThứ:      6                Ngày: 27/11/2026",
                "task": "Phát triển Linh vật Capybara 2.5D (Spine/Rigby), Theme Noel & Rừng Trúc, Hệ thống Live-Ops và Hiệu ứng Âm thanh.",
                "morning_res": "Dựng khung xương và mesh liền khối cho linh vật Capybara 2.5D (Rigby2D / Spine 4.2) từ ảnh gốc (rigby_capybara.py) với 7 biểu cảm sống động (idle, found, cheer, sad, think, dizzy, yawn) và trang phục mùa đông (winter skin: mũ len & khăn quàng cổ); tích hợp Capybara vào HomeScene, MapScene và tái cấu trúc gọn gàng 2 popup Victory / Retry trong GameScene; vẽ và tách nền bộ 9 đầu thú Chibi (public/assets/skins/classic_animals/) cho chế độ Classic.",
                "afternoon_res": "Nâng cấp Theme 2.5D: Bamboo Forest (Ống Tre Khắc Đốt + Nền Rừng Trúc) và Ống Khói Noel 2.5D; bổ sung lớp che ống bị khóa có điều kiện (thân trúc kín / hộp quà ruy-băng Noel tự mở); phát triển hệ thống Live-Ops: Bảng chọn Avatar 9 con vật, chuyển đổi Classic/Event, thu thập Bông Tuyết / Quýt Yuzu và Gift Exchange Shop, Vòng quay hằng ngày Daily Spin hỗ trợ kéo xoay theo lực tay, xác nhận 2 lần nút Hint/Tube, Remote Config (remote_manifest.json); bổ sung hiệu ứng nghiêng theo quán tính khi kéo bi, vệt sáng lấp lánh, nảy ống đích và nhạc nền kalimba thư giãn (sound.ts).",
                "exp": "Tận dụng công nghệ hoạt hình 2.5D Rigby/Spine và tối ưu hóa hệ thống Live-Ops dạng cấu hình động giúp game có sức sống mãnh liệt, chuyển động mượt mà và dễ dàng cập nhật sự kiện mùa vụ mà không cần build lại mã nguồn."
            }
        ]
    },

    # TUẦN 12: 30/11/2026 – 04/12/2026 (2 ngày tính đến hôm nay 01/12/2026)
    {
        "week_num": 12,
        "date_range": "30/11/2026    - 04/12/2026",
        "days": [
            {
                "title": "Tuần: 12\nThứ:      2                Ngày: 30/11/2026",
                "task": "Cân bằng sinh màn chơi, Tối ưu Responsive/Footer Mobile, Capybara Noel 2D, Splash Screen & Global Debug Hub.",
                "morning_res": "Khắc phục lỗi kẹp khóa trong bộ sinh màn chơi (generator.ts) và cân bằng đường cong độ khó (consecutive_fails trong ProgressionState, Generator.paramsForLevel); xây dựng Admin Level Checker và tách Global Debug Hub (debug.ts, debug_hub.ts 4 tab với FAB kéo thả bám cạnh màn hình, FPS Overlay, chuyển đổi linh vật, Research Benchmark CSV/JSON).",
                "afternoon_res": "Thiết kế Capybara Noel 2D (sprite sheet 16 frames chuẩn Chunky Kawaii), Logo App Icon & HTML Splash Screen đồng bộ BootScene; tối ưu layout.ts hỗ trợ safe-area-inset-*, Footer dùng chung (696x128), Responsive Autoscale cho điện thoại màn hình dài, tăng cỡ chữ (+3px) và vùng chạm mobile; cấu hình Capacitor Android, nâng âm lượng BGM và thêm rung phản hồi khi hoàn thành ống.",
                "exp": "Tối ưu hóa bố cục theo safe-area-inset kết hợp tách biệt công cụ Debug Hub toàn cục ngay khi thiết lập build mobile giúp kiểm thử đa tỷ lệ màn hình nhanh chóng và đồng nhất."
            },
            {
                "title": "Tuần: 12\nThứ:      3                Ngày: 01/12/2026",
                "task": "Chính xác hóa Solver/Hint Engine, Hệ thống Đống lửa Chuỗi thắng, Kiểm thử 500 màn (350 Tests) & Build Android APK.",
                "morning_res": "Chính xác hóa trạng thái Fail/Retry (bỏ Soft Deadlock giữa chừng, chỉ bật Level Failed khi hết nước no_moves, thêm findSolvableUndoSteps, nút Retry 2 chạm, phóng to Auto-Finish 360x72); nâng cấp Hint Engine (Solver.solveStateBudgeted / findHint 8000 nodes / 180ms, nhấc đoạn bi nguồn, viền sáng và mũi tên gợi ý); tinh giản cụm nút HomeScene và căn giữa chính xác Capybara trong vòng spotlight & mọi popup ở tỷ lệ 16:9 / 20:9.",
                "afternoon_res": "Xây dựng Hệ thống giữ chuỗi thắng & Đống lửa sưởi ấm Capybara (streak.ts 5 cấp độ lửa, CampfireFlame, cơ chế Cứu chuỗi bằng Xu, âm thanh playFlameIgnite / playFlameLevelUp, tuyết rơi nhẹ Home); tạo bộ chẩn đoán level_case.ts & tools/level_table.ts xuất LEVEL_CHECKS.md quét 2.456 tổ hợp (level 1-500 x Tier 1-5) pass 100%, rà soát lập bug.md, mở rộng tests/run_tests.ts đạt 350 passed / 0 failed (tsc 0 errors, build pass); generate 26 asset PNG icon/splash và build thành công Android Debug APK (app-debug.apk).",
                "exp": "Kết hợp bộ kiểm thử tự động quy mô lớn (350 unit tests và 2.456 tổ hợp kiểm tra màn chơi) cùng cơ chế giữ chân người chơi (Đống lửa chuỗi thắng) giúp hoàn thiện đồng thời chất lượng kỹ thuật lẫn trải nghiệm cảm xúc."
            }
        ]
    }
]

# Flatten all days
all_days = []
for w in weeks_schedule:
    all_days.extend(w["days"])

print(f"Total days generated: {len(all_days)} (Starts 18/09, 4 Saturdays, ends TODAY: 01/12/2026)")

def format_cell(cell, text, bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(font_size)
    run.bold = bold
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')
    rPr.append(rFonts)

def update_docx_file(source_template, target_docx):
    print(f"Reading from template: {source_template} -> Target: {target_docx}")
    doc = docx.Document(source_template)

    # 1. Update Table 3 (Phiếu theo dõi tiến độ) - 15 weeks
    t3 = doc.tables[3]
    weeks_updates = [
        ("1", "18/09/2026    - 19/09/2026"),
        ("2", "21/09/2026    - 26/09/2026"),
        ("3", "28/09/2026    - 03/10/2026"),
        ("4", "05/10/2026    - 10/10/2026"),
        ("5", "12/10/2026    - 16/10/2026"),
        ("6", "19/10/2026    - 23/10/2026"),
        ("7", "26/10/2026    - 30/10/2026"),
        ("8", "02/11/2026    - 06/11/2026"),
        ("9", "09/11/2026    - 13/11/2026"),
        ("10", "16/11/2026   - 20/11/2026"),
        ("11", "23/11/2026   - 27/11/2026"),
        ("12", "30/11/2026   - 04/12/2026"),
        ("13", "07/12/2026   - 11/12/2026"),
        ("14", "14/12/2026   - 18/12/2026"),
        ("15", "21/12/2026   - 25/12/2026"),
    ]
    for idx, (w_num, date_range) in enumerate(weeks_updates):
        r_idx = idx + 1
        if r_idx < len(t3.rows):
            format_cell(t3.rows[r_idx].cells[0], w_num, bold=True, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
            format_cell(t3.rows[r_idx].cells[1], date_range, bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
    print("Table 3 updated for 15 weeks.")

    # 2. Update Table 4 (Nội dung nhật ký)
    t4 = doc.tables[4]
    needed_rows = len(all_days) * 4 # 54 * 4 = 216 rows

    while len(t4.rows) < needed_rows:
        rem = len(t4.rows) % 4
        new_tr = parse_xml(t4.rows[rem]._tr.xml)
        t4._tbl.append(new_tr)

    while len(t4.rows) > needed_rows:
        t4._tbl.remove(t4.rows[-1]._tr)

    print(f"Table 4 adjusted to {len(t4.rows)} rows ({len(t4.rows)//4} days).")

    for day_idx, day_info in enumerate(all_days):
        base_r = day_idx * 4

        # Row 0: Title row
        r0 = t4.rows[base_r]
        format_cell(r0.cells[0], day_info["title"], bold=True, font_size=13, align=WD_ALIGN_PARAGRAPH.LEFT)

        # Row 1: Headers
        r1 = t4.rows[base_r + 1]
        format_cell(r1.cells[0], "Thời gian", bold=True, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        format_cell(r1.cells[1], "Công việc được giao", bold=True, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        format_cell(r1.cells[2], "Kết quả thực hiện", bold=True, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        format_cell(r1.cells[3], "Kinh nghiệm", bold=True, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)

        # Row 2: Morning
        r2 = t4.rows[base_r + 2]
        format_cell(r2.cells[0], "08:30 - 12:00", bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        format_cell(r2.cells[1], day_info["task"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
        format_cell(r2.cells[2], day_info["morning_res"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
        format_cell(r2.cells[3], day_info["exp"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)

        # Row 3: Afternoon
        r3 = t4.rows[base_r + 3]
        format_cell(r3.cells[0], "13:00 - 17:00", bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        format_cell(r3.cells[1], day_info["task"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
        format_cell(r3.cells[2], day_info["afternoon_res"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
        format_cell(r3.cells[3], day_info["exp"], bold=False, font_size=12, align=WD_ALIGN_PARAGRAPH.LEFT)

    doc.save(target_docx)
    print(f"Saved cleanly to: {target_docx}")

if __name__ == "__main__":
    template_src = r"c:\Users\ADMIN\Desktop\STUDY\docs\BM01b_So_nhat_ky_thuc_tap.docx"
    template_temp = r"c:\Users\ADMIN\Desktop\STUDY\docs\BM01b_clean_template_temp7.docx"
    shutil.copyfile(template_src, template_temp)

    # 1. Update INTERN FINNAL files
    intern_files = [
        r"C:\Users\ADMIN\Desktop\INTERN FINNAL\BM01b So nhat ky TTTN.docx",
        r"C:\Users\ADMIN\Desktop\INTERN FINNAL\BM01b So nhat ky TTTN (3 Tuan).docx",
        r"C:\Users\ADMIN\Desktop\INTERN FINNAL\Nhật ký thực tập tốt nghiệp_Phạm Thái Bảo.docx",
        r"C:\Users\ADMIN\Desktop\INTERN FINNAL\Sổ Nhật Ký TTTN official.docx"
    ]
    for target in intern_files:
        if os.path.exists(target):
            update_docx_file(template_temp, target)

    # 2. Update STUDY docx
    study_docx = r"c:\Users\ADMIN\Desktop\STUDY\docs\BM01b_So_nhat_ky_thuc_tap.docx"
    update_docx_file(template_temp, study_docx)

    if os.path.exists(template_temp):
        os.remove(template_temp)

    # 3. Generate BM01b Markdown file
    md_header = """# BM01b — SỔ NHẬT KÝ THỰC TẬP TỐT NGHIỆP
### BỘ GIÁO DỤC VÀ ĐÀO TẠO
### TRƯỜNG ĐẠI HỌC HOA SEN — KHOA CÔNG NGHỆ
**HỌC KỲ 2631 NĂM HỌC 2026 - 2027**

| Họ và tên sinh viên | : PHẠM THÁI BẢO |
| :--- | :--- |
| **Mã số sinh viên** | : 22114919 |
| **Ngành đào tạo** | : CÔNG NGHỆ THÔNG TIN |
| **Lớp** | : QL21111 |
| **Đơn vị thực tập** | : CÔNG TY TNHH ALPACA SOLUTIONS |
| **Thời gian thực tập** | : Từ ngày 14/09/2026 đến ngày 26/12/2026 |

*Thành phố Hồ Chí Minh, tháng 12 năm 2026*

| **Một số lưu ý:** Sinh viên đánh số trang liên tục trong sổ nhật ký thực tập. Sinh viên ghi chép đầy đủ các công việc được giao, các công việc đã hoàn tất, các kinh nghiệm cũng như những nhận xét rút ra từ những công việc này. Cuối mỗi tuần, sinh viên gửi sổ nhật ký thực tập đến người hướng dẫn xem xét để đánh giá và ký xác nhận. Sinh viên dùng sổ nhật ký thực tập để viết báo cáo thực tập. Sinh viên ghi theo thứ tự thời gian. Mỗi sinh viên phải có sổ nhật ký thực tập riêng, mặc dù nhiều sinh viên có thể thực tập tại cùng đơn vị. |

---

### PHIẾU THEO DÕI TIẾN ĐỘ THỰC TẬP TỐT NGHIỆP
**HỌC KỲ 2631 NĂM HỌC 2026 - 2027**

| Họ và tên sinh viên | : PHẠM THÁI BẢO |
| :--- | :--- |
| **Mã số sinh viên** | : 22114919 |
| **Ngành đào tạo** | : CÔNG NGHỆ THÔNG TIN |
| **Lớp** | : QL21111 |
| **Đơn vị thực tập** | : CÔNG TY TNHH ALPACA SOLUTIONS |
| **Người hướng dẫn** | : |

*Ghi chú: Sinh viên phải xuất trình sổ nhật ký thực tập và phiếu theo dõi thực tập hàng tuần để người hướng dẫn kiểm tra và ký tên.*

| Tuần | Từ ngày đến ngày | Họ tên và chữ ký của người hướng dẫn |
| :---: | :---: | :---: |
| 1 | 18/09/2026 - 19/09/2026 | |
| 2 | 21/09/2026 - 26/09/2026 | |
| 3 | 28/09/2026 - 03/10/2026 | |
| 4 | 05/10/2026 - 10/10/2026 | |
| 5 | 12/10/2026 - 16/10/2026 | |
| 6 | 19/10/2026 - 23/10/2026 | |
| 7 | 26/10/2026 - 30/10/2026 | |
| 8 | 02/11/2026 - 06/11/2026 | |
| 9 | 09/11/2026 - 13/11/2026 | |
| 10 | 16/11/2026 - 20/11/2026 | |
| 11 | 23/11/2026 - 27/11/2026 | |
| 12 | 30/11/2026 - 04/12/2026 | |
| 13 | 07/12/2026 - 11/12/2026 | |
| 14 | 14/12/2026 - 18/12/2026 | |
| 15 | 21/12/2026 - 25/12/2026 | |

---

### NỘI DUNG NHẬT KÝ CHI TIẾT THEO NGÀY (56 NGÀY LÀM VIỆC — TỪ 18/09/2026 ĐẾN HÔM NAY 01/12/2026)

"""

    md_body = ""
    for day in all_days:
        clean_title = day["title"].replace("\n", " ")
        md_body += f"""| {clean_title} <td colspan=4/> |
| :--- | :--- | :--- | :--- |
| **Thời gian** | **Công việc được giao** | **Kết quả thực hiện** | **Kinh nghiệm** |
| 08:30 - 12:00 | {day["task"]} | {day["morning_res"]} | {day["exp"]} |
| 13:00 - 17:00 | {day["task"]} | {day["afternoon_res"]} | {day["exp"]} |

"""

    with open(r"c:\Users\ADMIN\Desktop\STUDY\docs\BM01b_So_nhat_ky_thuc_tap.md", "w", encoding="utf-8") as f:
        f.write(md_header + md_body)
    print("BM01b_So_nhat_ky_thuc_tap.md written.")

    # 4. Generate nhật ký dự án.md for STUDY and STUDY/docs
    weeks_meta = [
        ("TUẦN 1: KHỞI TẠO DỰ ÁN, PHÂN TÍCH YÊU CẦU & THIẾT LẬP TECH STACK", "18/09/2026 – 19/09/2026", 2),
        ("TUẦN 2: THIẾT KẾ CSDL POSTGRESQL & MODULE HỒ SƠ DỰ ÁN CỐT LÕI", "21/09/2026 – 26/09/2026", 6),
        ("TUẦN 3: ĐÁNH GIÁ KIẾN TRÚC, CẮT BỎ OVER-ENGINEERING & TINH GỌN ROUTING", "28/09/2026 – 03/10/2026", 6),
        ("TUẦN 4: TRỤ CỘT ĐỀ XUẤT ĐỒ ÁN, BÁO CÁO ĐÁNH GIÁ & TIÊU CHÍ KHẢO NGHIỆM", "05/10/2026 – 10/10/2026", 6),
        ("TUẦN 5: BAN HÀNH ADR 0001, TRIỂN KHAI 6 TRACER-BULLET TICKETS & NGHIỆM THU V1", "12/10/2026 – 16/10/2026", 5),
        ("TUẦN 6: CONTEXTUAL APPLICATION PITCH, PHÒNG THỦ KỸ THUẬT & STAR WIZARD", "19/10/2026 – 23/10/2026", 5),
        ("TUẦN 7: ATS EYE-VIEW HEATMAP, INTERVIEW WAR ROOM & DIGITAL BUSINESS CARD", "26/10/2026 – 30/10/2026", 5),
        ("TUẦN 8: APPLICATION KANBAN, SMART JOB STUDIO, CV PARSER & DUAL-BADGE HUB", "02/11/2026 – 06/11/2026", 5),
        ("TUẦN 9: PUBLIC OFFER PORTAL, LANDING PAGE 3D, COMMUNITY FEED & ĐỒNG BỘ ĐỊNH DANH", "09/11/2026 – 13/11/2026", 5),
        ("TUẦN 10: SPEC-DRIVEN DEVELOPMENT (TASK-027), NGHIỆM THU PHASE 1 & KHẢO SÁT GAME ENGINE", "16/11/2026 – 20/11/2026", 5),
        ("TUẦN 11: KHỞI TẠO NOZVI BALL SORT, CORE LOGIC, KIỂM THỬ 68/68 TESTS, CAPYBARA 2.5D & LIVE-OPS", "23/11/2026 – 27/11/2026", 4),
        ("TUẦN 12: RESPONSIVE MOBILE, HINT ENGINE, CAPYBARA NOEL 2D, ĐỐNG LỬA STREAK & ANDROID APK (ĐẾN HÔM NAY 01/12/2026)", "30/11/2026 – 01/12/2026", 2)
    ]

    nk_header = """# 📓 NHẬT KÝ DỰ ÁN THỰC TẬP TỐT NGHIỆP
### DỰ ÁN 1: HỆ THỐNG PROFILEHUB (PROJECT-DRIVEN AI CV BUILDER)
### DỰ ÁN 2: HỆ THỐNG NOZVI BALL SORT (PHASER 3 + TYPESCRIPT + VITE 2D GAME)

* **Họ và tên sinh viên:** PHẠM THÁI BẢO
* **Mã số sinh viên:** 22114919
* **Ngành:** CÔNG NGHỆ THÔNG TIN
* **Đơn vị thực tập:** CÔNG TY TNHH ALPACA SOLUTIONS
* **Dự án thực hiện:**
  1. **ProfileHub Platform:** Hệ thống Quản lý Hồ sơ & Tạo CV Định hướng Dự án bằng AI.
  2. **NOZVI Ball Sort:** Dự án Game Giải đố Thư giãn Đa Nền tảng 2.5D (Phaser 3 + TypeScript + Vite + Rigby2D/Spine).
* **Thời gian ghi nhật ký:** 18/09/2026 – 01/12/2026 (Bắt đầu từ 18/09/2026 đến hôm nay 01/12/2026; 4 tuần đầu có Thứ Bảy; từ tuần 5 chỉ làm Thứ Hai đến Thứ Sáu; Thứ Ba 24/11/2026 nghỉ phép theo quy định)

---

## 📌 TÓM TẮT ĐỊNH HƯỚNG CHIẾN LƯỢC & BƯỚC NGOẶT KIẾN TRÚC (PIVOT)
Trong 11 tuần phát triển tính đến hôm nay (**01/12/2026**), quá trình thực tập tại Alpaca Solutions đã đạt được những cột mốc bứt phá với tốc độ phát triển cao (Vibe Coding):

### GIAI ĐOẠN 1: DỰ ÁN PROFILEHUB (TUẦN 1 – TUẦN 10)
1. **Khởi tạo và xây dựng nền tảng (Tuần 1 – Tuần 2):**
   - Khởi tạo kiến trúc dự án từ ngày 18/09/2026 với React 18, TypeScript (Strict Mode) và Supabase.
   - Xây dựng các module cốt lõi: Quản lý đồ án (MyProjects), Quản lý chứng chỉ (Certificates), tương tác Canvas WYSIWYG chuẩn A4.
2. **Dũng cảm cắt bỏ các tính năng rườm rà (Pruned Over-Engineering - Tuần 3):**
   - ❌ **Cắt bỏ Microservice Python Chatbot (`chatbot_service/`):** Chuyển toàn bộ logic khai phá từ khóa sang TypeScript native service trên 1 codebase duy nhất, loại bỏ hạ tầng triển khai cồng kềnh.
   - ❌ **Cắt bỏ Xác thực Giảng viên (`Teacher Verification` / `is_verified`):** Loại bỏ toàn bộ controller/route/view chấm điểm của giảng viên do tạo nút thắt cổ chai lớn trong thực tế. Thay thế bằng **Bằng chứng thực chiến (Evidence-Based)**: Link Live Demo, GitHub Repo và mã QR quét mở demo sản phẩm trực tiếp.
   - ❌ **Cắt bỏ Khảo sát MBTI & Chatbot phỏng vấn dài dòng:** Dồn 100% nguồn lực vào bài toán thực dụng: đưa dự án vào CV và tối ưu tương thích JD tuyển dụng.
3. **Hiện thực hóa Kiến trúc ADR 0001 & Bộ 6 Tracer-Bullet Tickets (Tuần 5):**
   - Hoàn thành trọn vẹn luồng **Project-Driven CV Builder**: Tách biệt dự án trong CV (`CV Project Instance`) và dự án gốc (`Master Project`), hỗ trợ Reverse Sync thông minh, Scoped Contribution (nhóm vs cá nhân), Project Fit Explainer xếp hạng theo JD, STAR Diff Review có kiểm định Anti-Hallucination, Page-Budget Guard đo lường khổ in A4 với 1-Click Auto-Condense, và Evidence Showcase QR.
4. **Mở rộng các Module nâng cao & Khớp nối thông minh (Tuần 6 – Tuần 8):**
   - **Contextual Application Pitch (ADR 0002) & Project Defense Briefing:** Luyện tập bảo vệ đồ án trước câu hỏi hóc búa của Tech Lead.
   - **STAR Diagnostic Engine & Rewrite:** Phân tích cấu trúc viên đạn theo phương pháp STAR, cung cấp gợi ý viết lại có số liệu định lượng.
   - **ATS Eye-View Heatmap & Interview War Room:** Mô phỏng góc nhìn hệ thống ATS (F-pattern scan) và phòng luyện phỏng vấn áp lực cao.
   - **Application Kanban Tracker & Candidate Pipeline Drag-Drop:** Quản lý vòng đời ứng tuyển với trải nghiệm kéo thả trực quan.
   - **Xác thực MST Doanh Nghiệp & Tích Xanh:** Chống mạo danh HR, đảm bảo môi trường tuyển dụng minh bạch.
   - **Smart Job Studio & Smart CV Parser:** Tự động trích xuất kỹ năng từ JD và CV tải lên, khớp nối ứng viên tức thì và tự động điền Master Profile.
   - **Multi-Theme PDF Styler:** Tùy biến theme và màu sắc xuất CV chuẩn in ấn A4 chuyên nghiệp.
5. **Cổng Offer Công Khai, Landing Page 3D, Định Danh Tài Khoản & Spec-Driven Development (Tuần 9 – Tuần 10):**
   - **Public Offer Portal & Executive Dossier Export:** Cổng nhận offer trực tuyến và xuất hồ sơ ứng viên chuyên sâu cho doanh nghiệp.
   - **Interactive 3D WebGL Crystal Hero & 3D Tilt Card:** Giao diện Landing Page tương tác 3D WebGL hiện đại.
   - **Career Community Feed (/feed):** Mạng xã hội chia sẻ đồ án và ứng tuyển nhanh từ bài đăng.
   - **Đồng bộ định danh tài khoản Google OAuth:** Hiển thị tên tài khoản và avatar Google OAuth đồng bộ trên HeaderBar, Dashboard và MyProfile; auto-redirect khi xác thực thành công.
   - **Spec-Driven Development (TASK-027):** Hoàn thiện module giám sát mạng và độ trễ SSE thời gian thực với cơ chế tự động kết nối lại (Auto-Reconnect Exponential Backoff).
   - Nghiệm thu thành công giai đoạn 1 của kỳ thực tập với ban lãnh đạo công ty Alpaca Solutions.

---

### GIAI ĐOẠN 2: DỰ ÁN NOZVI BALL SORT (TUẦN 10 – TUẦN 12 ĐẾN HÔM NAY 01/12/2026)
1. **Nghiên cứu Game Engine & Pipeline phát triển Game 2D (Cuối Tuần 10):**
   - Tiếp nhận phân công dự án mới NOZVI Game Studio nhằm mở rộng các tính năng tương tác người dùng (Engagement & Retention).
   - Khảo sát các công nghệ game 2D (Godot, Phaser 3, PixiJS); phân tích cơ chế game loop, scene lifecycle và asset loading.
   - Nghiên cứu cơ chế gameplay cốt lõi của dòng game Ball Sort và quy trình (pipeline) phát triển game 2D trên web/mobile (20/11/2026).
2. **Khởi tạo và Phát triển Core Engine NOZVI Ball Sort (Tuần 11):**
   - Thử nghiệm prototype thực nghiệm và thống nhất giải pháp công nghệ **Phaser 3 + TypeScript + Vite** cho tốc độ tải cực nhanh (< 1 giây) và dung lượng siêu nhẹ trên web mobile.
   - Hoàn thiện trọn vẹn bộ core logic: `engine.ts` (luật chơi rót bóng), `solver.ts` (giải đố tự động BFS/A*), `generator.ts` (sinh màn chơi đảm bảo luôn có lời giải Solvability Guarantee), `progression.ts`, `session.ts`, `energy.ts`.
   - Viết bộ kiểm thử tự động toàn diện core game (`tests/run_tests.ts`) với **68/68 test cases pass 100%**.
   - Thiết lập bộ tài liệu chuẩn phong cách đồ họa **Chunky Kawaii Vector** (`art_style_guide_duolingo_chunky_cartoon.md`) lấy cảm hứng từ phim hoạt hình Duolingo.
3. **Đột phá Đồ họa 2.5D, Linh vật Capybara & Hệ thống Live-Ops Hiện đại (27/11/2026):**
   - **Linh vật Capybara 2.5D:** Dựng khung xương và mesh liền khối bằng Rigby2D / Spine 4.2 (`rigby_capybara.py`) với 7 biểu cảm sống động (`idle`, `found`, `cheer`, `sad`, `think`, `dizzy`, `yawn`) và trang phục mùa đông (`winter` skin: mũ len & khăn quàng cổ liền mạch); tích hợp tương tác vào `HomeScene`, `MapScene`, `Victory/Retry popups`.
   - **Đồ họa & Theme 2.5D:** Bộ 9 đầu thú Chibi cho chế độ Classic; nâng cấp Theme Bamboo Forest (Ống Tre Khắc Đốt 2.5D + Nền Rừng Trúc) và Ống Khói Noel 2.5D; bổ sung lớp che ống bị khóa có điều kiện (thân trúc kín / hộp quà Noel).
   - **Hệ thống Live-Ops & Hiệu ứng:** Avatar 9 thú Chibi, cơ chế chuyển đổi Classic/Event, hệ thống thu thập Bông Tuyết / Quýt Yuzu, Cửa hàng đổi quà Gift Exchange Shop, Vòng quay hằng ngày Daily Spin tương tác kéo tay theo quán tính, xác nhận 2 lần nút trợ năng Hint/Tube, Remote Config (`remote_manifest.json`) tự động mở sự kiện lúc 00:00; hiệu ứng vệt sáng lấp lánh, nảy ống đích khi thả bóng và nhạc nền kalimba thư giãn (`sound.ts`).
4. **Hoàn thiện Gameplay Solver, Capybara Noel 2D, Hệ thống Đống lửa Chuỗi thắng & Android APK (Tuần 12 — Đến hôm nay 01/12/2026):**
   - **Gameplay, Solver & Hint Engine:** Loại bỏ Soft Deadlock giữa chừng, chỉ bật Level Failed khi thực sự hết nước (`no_moves`), bổ sung `findSolvableUndoSteps()`, nâng cấp `Solver.findHint()` (8000 nodes / 180ms) hiển thị viền sáng và mũi tên gợi ý, phóng to nút Auto-Finish (`360×72`) và thêm nút Retry 2 chạm.
   - **Giao diện Tối giản, Capybara Noel 2D & Mobile Adaptive:** Thiết kế Capybara Noel 2D (sprite sheet 16 frames), Logo App Icon & HTML Splash Screen đồng bộ `BootScene`; tối ưu `layout.ts` hỗ trợ `safe-area-inset-*`, Footer `696×128` và Responsive cho điện thoại màn hình dài.
   - **Global Debug Hub & Research Benchmark:** Tách biệt Debug Hub 4 tab với nút FAB kéo thả bám cạnh màn hình, FPS Overlay, chuyển đổi linh vật và xuất dữ liệu benchmark CSV/JSON (`research.ts`).
   - **Hệ thống Đống lửa Chuỗi thắng (`streak.ts` & `CampfireFlame`):** 5 cấp độ ngọn lửa cạnh Capybara, cơ chế Cứu chuỗi bằng Xu, hiệu ứng âm thanh `playFlameIgnite()` / `playFlameLevelUp()`.
   - **Kiểm thử & Đóng gói Android:** Quét bảng kiểm tra 500 màn (`LEVEL_CHECKS.md` — **2.456/2.456 tổ hợp pass**), mở rộng bộ test tự động đạt **350/350 passed** (`tsc --noEmit` 0 lỗi, `npm run build` pass) và build thành công `app-debug.apk` qua Capacitor.
   - Quá trình thực tập tiếp tục diễn ra theo kế hoạch (Phiếu theo dõi tiến độ đến hết tháng 12/2026).

---

"""

    nk_body = ""
    current_idx = 0
    for theme, date_range, day_count in weeks_meta:
        nk_body += f"## 📅 {theme} ({date_range})\n\n"
        for _ in range(day_count):
            day = all_days[current_idx]
            current_idx += 1
            title_lines = day["title"].split("\n")
            thu = "Thứ " + title_lines[1].split("Thứ:")[1].split("Ngày:")[0].strip()
            ngay = title_lines[1].split("Ngày:")[1].strip()
            
            nk_body += f"### 🔴 {thu} ({ngay})\n"
            nk_body += f"* **Thời gian:** 08:30 – 17:00 (Sáng: 08:30 - 12:00 | Chiều: 13:00 - 17:00)\n"
            nk_body += f"* **Công việc được giao:** {day['task']}\n"
            nk_body += f"* **Kết quả thực hiện:**\n"
            nk_body += f"  * Sáng (08:30 - 12:00): {day['morning_res']}\n"
            nk_body += f"  * Chiều (13:00 - 17:00): {day['afternoon_res']}\n"
            nk_body += f"* **Kinh nghiệm rút ra:** {day['exp']}\n\n"

    with open(r"c:\Users\ADMIN\Desktop\STUDY\nhật ký dự án.md", "w", encoding="utf-8") as f:
        f.write(nk_header + nk_body)
    with open(r"c:\Users\ADMIN\Desktop\STUDY\docs\nhật ký dự án.md", "w", encoding="utf-8") as f:
        f.write(nk_header + nk_body)
    print("Both nhật ký dự án.md files written successfully.")

