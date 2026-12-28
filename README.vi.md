> [English](README.md) | **Tiếng Việt**

# Awesome MariaDB Vietnam

Danh sách chọn lọc các tài nguyên MariaDB hữu ích cho lập trình viên Việt Nam:
tài liệu chính thức, thư viện kết nối, công cụ, tích hợp AI và MCP, MariaDB
Vector, tài liệu học và nội dung cộng đồng bằng tiếng Việt. Mọi liên kết đều
được kiểm tra khi thêm và được CI kiểm tra lại hằng tuần.

> Dự án cá nhân độc lập. Không phải sản phẩm chính thức của, và không được
> MariaDB Foundation hay MariaDB plc bảo trợ. MariaDB là nhãn hiệu của
> MariaDB plc / MariaDB Foundation.

## Mục lục

- [Chính thức (Official)](#chính-thức-official)
- [Thư viện kết nối (Connectors)](#thư-viện-kết-nối-connectors)
- [Công cụ (Tools)](#công-cụ-tools)
- [AI và MCP (AI and MCP)](#ai-và-mcp-ai-and-mcp)
- [MariaDB Vector](#mariadb-vector)
- [Học tập (Learning)](#học-tập-learning)
- [Cộng đồng Việt Nam (Vietnamese community)](#cộng-đồng-việt-nam-vietnamese-community)
- [Công cụ cho tiếng Việt (Vietnamese-specific tools)](#công-cụ-cho-tiếng-việt-vietnamese-specific-tools)
- [Nhà cung cấp MariaDB được quản lý (Managed MariaDB providers)](#nhà-cung-cấp-mariadb-được-quản-lý-managed-mariadb-providers)

## Chính thức (Official)

- [MariaDB Foundation](https://mariadb.org) - Trang chủ của dự án mã nguồn mở MariaDB Server.
- [MariaDB Server on GitHub](https://github.com/MariaDB/server) - Mã nguồn; lỗi được theo dõi trên Jira riêng của MariaDB.
- [Downloads](https://mariadb.org/download/) - Gói cài đặt và cấu hình kho phần mềm cho mọi phiên bản còn hỗ trợ.
- [MariaDB Documentation](https://mariadb.com/docs/server/) - Tài liệu tham chiếu máy chủ: câu lệnh SQL, hàm, biến hệ thống, storage engine.
- [MariaDB Foundation documentation hub](https://mariadb.org/documentation/) - Điểm vào tài liệu do cộng đồng quanh Foundation duy trì.
- [Official Docker image](https://hub.docker.com/_/mariadb) - Image container dùng trong hầu hết môi trường máy cá nhân và CI.
- [mariadb-docker](https://github.com/MariaDB/mariadb-docker) - Mã nguồn của image Docker, gồm cả `healthcheck.sh`.

## Thư viện kết nối (Connectors)

- [MariaDB Connector/C](https://github.com/mariadb-corporation/mariadb-connector-c) - Thư viện client C, nền tảng của nhiều connector khác.
- [MariaDB Connector/J](https://github.com/mariadb-corporation/mariadb-connector-j) - Driver JDBC cho Java và các ngôn ngữ chạy trên JVM.
- [MariaDB Connector/Node.js](https://github.com/mariadb-corporation/mariadb-connector-nodejs) - Driver Node.js dựa trên Promise.
- [MariaDB Connector/ODBC](https://github.com/mariadb-corporation/mariadb-connector-odbc) - Driver ODBC.
- [MariaDB Connector/Python](https://github.com/mariadb-corporation/mariadb-connector-python) - Driver DB-API 2.0 viết bằng C.
- [Go MySQL Driver](https://github.com/go-sql-driver/mysql) - Driver `database/sql` phổ biến cho Go, dùng được với MariaDB.
- [MySqlConnector](https://github.com/mysql-net/MySqlConnector) - Driver ADO.NET bất đồng bộ cho .NET, hỗ trợ MariaDB.
- [node-mysql2](https://github.com/sidorares/node-mysql2) - Client Node.js nhanh, có prepared statement.
- [PyMySQL](https://github.com/PyMySQL/PyMySQL) - Client thuần Python, không cần biên dịch.
- [SQLx](https://github.com/launchbadge/sqlx) - SQL bất đồng bộ, kiểm tra lúc biên dịch cho Rust, hỗ trợ MySQL/MariaDB.

## Công cụ (Tools)

- [Adminer](https://www.adminer.org) - Trình quản trị cơ sở dữ liệu trên web chỉ gồm một tệp.
- [DBeaver](https://dbeaver.io) - Ứng dụng SQL đa nền tảng.
- [Flyway](https://github.com/flyway/flyway) - Migration SQL theo phiên bản.
- [gh-ost](https://github.com/github/gh-ost) - Đổi schema trực tuyến dựa trên binary log.
- [HeidiSQL](https://www.heidisql.com) - Ứng dụng client cho Windows.
- [Liquibase](https://github.com/liquibase/liquibase) - Quản lý thay đổi cơ sở dữ liệu bằng changelog.
- [MariaDB MaxScale](https://github.com/mariadb-corporation/MaxScale) - Proxy cơ sở dữ liệu: tách đọc/ghi, chuyển đổi dự phòng, tường lửa.
- [mariadb-operator](https://github.com/mariadb-operator/mariadb-operator) - Chạy MariaDB trên Kubernetes theo kiểu khai báo.
- [mydumper](https://github.com/mydumper/mydumper) - Sao lưu và khôi phục logic song song.
- [mysqld_exporter](https://github.com/prometheus/mysqld_exporter) - Xuất số liệu Prometheus cho MySQL và MariaDB.
- [MySQLTuner-perl](https://github.com/major/MySQLTuner-perl) - Script rà soát cấu hình, hỗ trợ MariaDB.
- [Percona Toolkit](https://github.com/percona/percona-toolkit) - Bộ công cụ dòng lệnh: checksum, lưu trữ, phân tích truy vấn.
- [phpMyAdmin](https://www.phpmyadmin.net) - Công cụ quản trị trên web.
- [Skeema](https://github.com/skeema/skeema) - Quản lý schema kiểu khai báo từ tệp SQL.
- [SQLFluff](https://github.com/sqlfluff/sqlfluff) - Công cụ kiểm tra và định dạng SQL, có phương ngữ MariaDB.

## AI và MCP (AI and MCP)

- [MariaDB AI Plugins](https://github.com/mariadb/ai-plugins) - Skills và máy chủ MCP chính thức cho các coding agent như Claude Code và Codex.
- [MariaDB AI Plugins site](https://ai-plugins.mariadb.org) - Tài liệu cài đặt và cấu hình plugin chính thức.
- [MariaDB/mcp](https://github.com/MariaDB/mcp) - Máy chủ MCP bằng Python trước đây, nay đã ngừng phát triển: hãy dùng AI Plugins chính thức.

## MariaDB Vector

- [Vectors reference](https://mariadb.com/docs/server/reference/sql-structure/vectors) - Kiểu `VECTOR`, các hàm `VEC_*` và `VECTOR INDEX` (MariaDB 11.7+, GA ở 11.8).
- [mariadb-vector-bench-vi](https://github.com/thanhan92f1/mariadb-vector-bench-vi) - Bộ đo recall, độ trễ và quét `mhnsw_ef_search` (của tác giả danh sách).

## Học tập (Learning)

- [MariaDB Foundation blog](https://mariadb.org/blog/) - Thông báo phát hành và bài viết kỹ thuật.
- [MariaDB Foundation on YouTube](https://www.youtube.com/@MariaDBFoundation) - Bài nói hội thảo và buổi sinh hoạt cộng đồng.
- [MariaDB resources](https://mariadb.com/resources/) - Webinar, sách trắng và hướng dẫn của MariaDB plc.
- [Training and tutorials](https://mariadb.com/kb/en/training-tutorials/) - Hướng dẫn từ cơ bản đến nâng cao.

## Cộng đồng Việt Nam (Vietnamese community)

- [Viblo: mariadb tag](https://viblo.asia/tags/mariadb) - Bài viết tiếng Việt về MariaDB trên Viblo.
- [Viblo: mysql tag](https://viblo.asia/tags/mysql) - Bài viết tiếng Việt về MySQL, phần lớn áp dụng được cho MariaDB.

## Công cụ cho tiếng Việt (Vietnamese-specific tools)

Các công cụ này của chính tác giả danh sách; được đưa vào vì chúng giải quyết
vấn đề riêng của văn bản tiếng Việt.

- [mariadb-collation-vi](https://github.com/thanhan92f1/mariadb-collation-vi) - Đo cách từng collation sắp xếp và so sánh tiếng Việt.
- [mariadb-dump-anonymize-vi](https://github.com/thanhan92f1/mariadb-dump-anonymize-vi) - Ẩn danh tệp `mariadb-dump` bằng dữ liệu giả tiếng Việt.
- [mariadb-fulltext-vi](https://github.com/thanhan92f1/mariadb-fulltext-vi) - Công cụ hỗ trợ tìm kiếm toàn văn tiếng Việt cho InnoDB `FULLTEXT`.

## Nhà cung cấp MariaDB được quản lý (Managed MariaDB providers)

Xếp theo thứ tự chữ cái; có mặt trong danh sách không phải là lời khuyên dùng.
Hãy tự so sánh phiên bản cung cấp, vùng, sao lưu và hỗ trợ.

- [Alibaba Cloud ApsaraDB RDS for MariaDB](https://www.alibabacloud.com/product/apsaradb-for-rds-mariadb) - MariaDB được quản lý trên Alibaba Cloud.
- [Amazon RDS for MariaDB](https://aws.amazon.com/rds/mariadb/) - MariaDB được quản lý trên AWS.
- [Elestio MariaDB](https://elest.io/open-source/mariadb) - MariaDB được quản lý, triển khai trên nhà cung cấp đám mây bạn chọn.
- [HiTechCloud vDB MariaDB](https://hitechcloud.vn/vdb-mariadb/) - MariaDB được quản lý của một nhà cung cấp đám mây tại Việt Nam.
- [MariaDB Cloud](https://mariadb.com/products/cloud/) - Dịch vụ được quản lý của MariaDB plc.

## Đóng góp

Mọi đề xuất đều được hoan nghênh — xem [CONTRIBUTING.md](CONTRIBUTING.md).
