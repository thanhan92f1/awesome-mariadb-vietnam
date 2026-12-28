> **English** | [Tiếng Việt](README.vi.md)

# Awesome MariaDB Vietnam

A curated list of MariaDB resources that are useful for Vietnamese developers:
official documentation, connectors, tools, AI and MCP integrations, MariaDB
Vector, learning material and Vietnamese-language community content. Every
link was checked when it was added and is re-checked weekly by CI.

> An independent personal project. Not an official product of, and not
> endorsed by, the MariaDB Foundation or MariaDB plc. MariaDB is a trademark
> of MariaDB plc / MariaDB Foundation.

## Contents

- [Official](#official)
- [Connectors](#connectors)
- [Tools](#tools)
- [AI and MCP](#ai-and-mcp)
- [MariaDB Vector](#mariadb-vector)
- [Learning](#learning)
- [Vietnamese community](#vietnamese-community)
- [Vietnamese-specific tools](#vietnamese-specific-tools)
- [Managed MariaDB providers](#managed-mariadb-providers)

## Official

- [MariaDB Foundation](https://mariadb.org) - Home of the open source MariaDB Server project.
- [MariaDB Server on GitHub](https://github.com/MariaDB/server) - Source code, issues are tracked in MariaDB's own Jira.
- [Downloads](https://mariadb.org/download/) - Release packages and repository configuration for every supported version.
- [MariaDB Documentation](https://mariadb.com/docs/server/) - Server reference: SQL statements, functions, system variables, storage engines.
- [MariaDB Foundation documentation hub](https://mariadb.org/documentation/) - Entry point to documentation maintained around the Foundation.
- [Official Docker image](https://hub.docker.com/_/mariadb) - Container image used by most local and CI setups.
- [mariadb-docker](https://github.com/MariaDB/mariadb-docker) - Source of the Docker image, including `healthcheck.sh`.

## Connectors

- [MariaDB Connector/C](https://github.com/mariadb-corporation/mariadb-connector-c) - C client library, base of several other connectors.
- [MariaDB Connector/J](https://github.com/mariadb-corporation/mariadb-connector-j) - JDBC driver for Java and JVM languages.
- [MariaDB Connector/Node.js](https://github.com/mariadb-corporation/mariadb-connector-nodejs) - Promise-based Node.js driver.
- [MariaDB Connector/ODBC](https://github.com/mariadb-corporation/mariadb-connector-odbc) - ODBC driver.
- [MariaDB Connector/Python](https://github.com/mariadb-corporation/mariadb-connector-python) - DB-API 2.0 driver written in C.
- [Go MySQL Driver](https://github.com/go-sql-driver/mysql) - The common `database/sql` driver for Go, works with MariaDB.
- [MySqlConnector](https://github.com/mysql-net/MySqlConnector) - Async ADO.NET driver for .NET, supports MariaDB.
- [node-mysql2](https://github.com/sidorares/node-mysql2) - Fast Node.js client with prepared statements.
- [PyMySQL](https://github.com/PyMySQL/PyMySQL) - Pure Python client, no compilation needed.
- [SQLx](https://github.com/launchbadge/sqlx) - Async, compile-time checked SQL for Rust with MySQL/MariaDB support.

## Tools

- [Adminer](https://www.adminer.org) - Single-file web database manager.
- [DBeaver](https://dbeaver.io) - Cross-platform desktop SQL client.
- [Flyway](https://github.com/flyway/flyway) - Versioned SQL migrations.
- [gh-ost](https://github.com/github/gh-ost) - Online schema migration using the binary log.
- [HeidiSQL](https://www.heidisql.com) - Desktop client for Windows.
- [Liquibase](https://github.com/liquibase/liquibase) - Database change management with changelogs.
- [MariaDB MaxScale](https://github.com/mariadb-corporation/MaxScale) - Database proxy: read/write split, failover, firewall.
- [mariadb-operator](https://github.com/mariadb-operator/mariadb-operator) - Run MariaDB on Kubernetes declaratively.
- [mydumper](https://github.com/mydumper/mydumper) - Parallel logical backup and restore.
- [mysqld_exporter](https://github.com/prometheus/mysqld_exporter) - Prometheus metrics exporter for MySQL and MariaDB.
- [MySQLTuner-perl](https://github.com/major/MySQLTuner-perl) - Configuration review script, supports MariaDB.
- [Percona Toolkit](https://github.com/percona/percona-toolkit) - Command line tools for checksums, archiving, query digest.
- [phpMyAdmin](https://www.phpmyadmin.net) - Web administration tool.
- [Skeema](https://github.com/skeema/skeema) - Declarative schema management from SQL files.
- [SQLFluff](https://github.com/sqlfluff/sqlfluff) - SQL linter and formatter with a MariaDB dialect.

## AI and MCP

- [MariaDB AI Plugins](https://github.com/mariadb/ai-plugins) - Official skills and MCP server for coding agents such as Claude Code and Codex.
- [MariaDB AI Plugins site](https://ai-plugins.mariadb.org) - Documentation for installing and configuring the official plugins.
- [MariaDB/mcp](https://github.com/MariaDB/mcp) - Earlier Python MCP server, now deprecated: use the official AI Plugins instead.

## MariaDB Vector

- [Vectors reference](https://mariadb.com/docs/server/reference/sql-structure/vectors) - `VECTOR` type, `VEC_*` functions and `VECTOR INDEX` (MariaDB 11.7+, GA in 11.8).
- [mariadb-vector-bench-vi](https://github.com/thanhan92f1/mariadb-vector-bench-vi) - Benchmark harness: recall, latency and `mhnsw_ef_search` sweeps (by the list author).

## Learning

- [MariaDB Foundation blog](https://mariadb.org/blog/) - Release announcements and technical posts.
- [MariaDB Foundation on YouTube](https://www.youtube.com/@MariaDBFoundation) - Conference talks and community sessions.
- [MariaDB resources](https://mariadb.com/resources/) - Webinars, white papers and guides from MariaDB plc.
- [Training and tutorials](https://mariadb.com/kb/en/training-tutorials/) - Tutorials for beginners through advanced users.

## Vietnamese community

- [Viblo: mariadb tag](https://viblo.asia/tags/mariadb) - Vietnamese-language articles about MariaDB on Viblo.
- [Viblo: mysql tag](https://viblo.asia/tags/mysql) - Vietnamese articles about MySQL, much of it applies to MariaDB.

## Vietnamese-specific tools

These are by the list author; listed because they address Vietnamese text.

- [mariadb-collation-vi](https://github.com/thanhan92f1/mariadb-collation-vi) - Measures how each collation sorts and compares Vietnamese.
- [mariadb-dump-anonymize-vi](https://github.com/thanhan92f1/mariadb-dump-anonymize-vi) - Anonymizes `mariadb-dump` files with Vietnamese fake data.
- [mariadb-fulltext-vi](https://github.com/thanhan92f1/mariadb-fulltext-vi) - Vietnamese full-text search helpers for InnoDB `FULLTEXT`.

## Managed MariaDB providers

Alphabetical; listing is not a recommendation. Compare versions offered,
regions, backups and support yourself.

- [Alibaba Cloud ApsaraDB RDS for MariaDB](https://www.alibabacloud.com/product/apsaradb-for-rds-mariadb) - Managed MariaDB on Alibaba Cloud.
- [Amazon RDS for MariaDB](https://aws.amazon.com/rds/mariadb/) - Managed MariaDB on AWS.
- [Elestio MariaDB](https://elest.io/open-source/mariadb) - Managed MariaDB deployed on the cloud provider you choose.
- [HiTechCloud vDB MariaDB](https://hitechcloud.vn/vdb-mariadb/) - Managed MariaDB from a cloud provider based in Vietnam.
- [MariaDB Cloud](https://mariadb.com/products/cloud/) - Managed service from MariaDB plc.

## Contributing

Suggestions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
