#!/usr/bin/env python3
"""Build `corpora/ironoak_kotlin/` — 100 strictly unique, realistic Kotlin SAST cases (50 TP / 50 TN).

Covers 4 Kotlin ecosystems (Ktor, Spring Boot/JDBC/Exposed, Android, Core JVM) across
14 CWE families. Every case is structurally distinct (zero rename-clone padding),
uses idiomatic Kotlin syntax, and pairs each real vulnerability with a genuine
hardened control in the same domain and API family.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "corpora" / "ironoak_kotlin"

# Each entry: (slug, cwe, cwe_family, description, tp_code, tn_code)
PAIRS: list[tuple[str, str, str, str, str, str]] = [
    # --- SQL Injection (CWE-89) ---
    (
        "ktor_order_search_sqli",
        "CWE-89",
        "sqli",
        "Ktor order lookup JDBC query",
        """\
package com.acme.orders

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.sql.Connection

fun Route.orderSearchRoute(conn: Connection) {
    get("/orders/search") {
        val customerCode = call.request.queryParameters["customer"] ?: ""
        val stmt = conn.createStatement()
        val sql = "SELECT order_id, total_cents FROM orders WHERE customer_code = '$customerCode'"
        val rs = stmt.executeQuery(sql)
        val ids = mutableListOf<String>()
        while (rs.next()) {
            ids.add(rs.getString("order_id"))
        }
        call.respondText(ids.joinToString(","))
    }
}
""",
        """\
package com.acme.orders

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.sql.Connection

fun Route.orderSearchSafeRoute(conn: Connection) {
    get("/orders/search") {
        val customerCode = call.request.queryParameters["customer"] ?: ""
        val sql = "SELECT order_id, total_cents FROM orders WHERE customer_code = ?"
        conn.prepareStatement(sql).use { ps ->
            ps.setString(1, customerCode)
            val rs = ps.executeQuery()
            val ids = mutableListOf<String>()
            while (rs.next()) {
                ids.add(rs.getString("order_id"))
            }
            call.respondText(ids.joinToString(","))
        }
    }
}
""",
    ),
    (
        "spring_customer_lookup_sqli",
        "CWE-89",
        "sqli",
        "Spring Boot JdbcTemplate customer lookup",
        """\
package com.acme.crm

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class CustomerLookupController(private val jdbc: JdbcTemplate) {
    @GetMapping("/api/customers")
    fun findByEmail(@RequestParam email: String): List<Map<String, Any>> {
        val query = "SELECT id, full_name, tier FROM customers WHERE email = '" + email + "'"
        return jdbc.queryForList(query)
    }
}
""",
        """\
package com.acme.crm

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class CustomerLookupSafeController(private val jdbc: JdbcTemplate) {
    @GetMapping("/api/customers")
    fun findByEmail(@RequestParam email: String): List<Map<String, Any>> {
        val query = "SELECT id, full_name, tier FROM customers WHERE email = ?"
        return jdbc.queryForList(query, email)
    }
}
""",
    ),
    (
        "exposed_invoice_report_sqli",
        "CWE-89",
        "sqli",
        "JetBrains Exposed raw exec vs typed DSL",
        """\
package com.acme.billing

import org.jetbrains.exposed.sql.transactions.TransactionManager
import org.jetbrains.exposed.sql.transactions.transaction

class InvoiceReportService {
    fun listByStatus(statusFilter: String): List<Long> {
        val results = mutableListOf<Long>()
        transaction {
            val raw = "SELECT id FROM invoices WHERE status = '$statusFilter' ORDER BY created_at DESC"
            TransactionManager.current().exec(raw) { rs ->
                while (rs.next()) {
                    results.add(rs.getLong(1))
                }
            }
        }
        return results
    }
}
""",
        """\
package com.acme.billing

import org.jetbrains.exposed.sql.Table
import org.jetbrains.exposed.sql.select
import org.jetbrains.exposed.sql.transactions.transaction

object InvoicesTable : Table("invoices") {
    val id = long("id")
    val status = varchar("status", 32)
}

class InvoiceReportSafeService {
    fun listByStatus(statusFilter: String): List<Long> = transaction {
        InvoicesTable
            .select { InvoicesTable.status eq statusFilter }
            .map { it[InvoicesTable.id] }
    }
}
""",
    ),
    (
        "android_sqlite_notes_sqli",
        "CWE-89",
        "sqli",
        "Android SQLiteDatabase rawQuery",
        """\
package com.acme.notes

import android.database.sqlite.SQLiteDatabase

class NotesRepository(private val db: SQLiteDatabase) {
    fun searchByTag(userTag: String): List<String> {
        val cursor = db.rawQuery(
            "SELECT title FROM notes WHERE tag = '$userTag' AND deleted = 0",
            null
        )
        val titles = mutableListOf<String>()
        cursor.use {
            while (it.moveToNext()) {
                titles.add(it.getString(0))
            }
        }
        return titles
    }
}
""",
        """\
package com.acme.notes

import android.database.sqlite.SQLiteDatabase

class NotesSafeRepository(private val db: SQLiteDatabase) {
    fun searchByTag(userTag: String): List<String> {
        val cursor = db.rawQuery(
            "SELECT title FROM notes WHERE tag = ? AND deleted = 0",
            arrayOf(userTag)
        )
        val titles = mutableListOf<String>()
        cursor.use {
            while (it.moveToNext()) {
                titles.add(it.getString(0))
            }
        }
        return titles
    }
}
""",
    ),
    (
        "jpa_product_catalog_sqli",
        "CWE-89",
        "sqli",
        "Spring JPA EntityManager createNativeQuery",
        """\
package com.acme.catalog

import jakarta.persistence.EntityManager
import org.springframework.stereotype.Repository

@Repository
class ProductCatalogRepo(private val em: EntityManager) {
    fun findBySkuPrefix(prefix: String): List<Any?> {
        val sql = "SELECT p.sku, p.price FROM products p WHERE p.sku LIKE '$prefix%'"
        return em.createNativeQuery(sql).resultList
    }
}
""",
        """\
package com.acme.catalog

import jakarta.persistence.EntityManager
import org.springframework.stereotype.Repository

@Repository
class ProductCatalogSafeRepo(private val em: EntityManager) {
    fun findBySkuPrefix(prefix: String): List<Any?> {
        val sql = "SELECT p.sku, p.price FROM products p WHERE p.sku LIKE :prefix"
        return em.createNativeQuery(sql)
            .setParameter("prefix", "$prefix%")
            .resultList
    }
}
""",
    ),
    (
        "jdbc_audit_sort_sqli",
        "CWE-89",
        "sqli",
        "JDBC dynamic ORDER BY and WHERE clause",
        """\
package com.acme.audit

import java.sql.Connection

class AuditLogDAO(private val conn: Connection) {
    fun fetchRecent(actor: String, sortCol: String): Int {
        val query = "SELECT COUNT(*) FROM audit_events WHERE actor = '$actor' ORDER BY $sortCol"
        conn.createStatement().use { st ->
            st.executeQuery(query).use { rs ->
                return if (rs.next()) rs.getInt(1) else 0
            }
        }
    }
}
""",
        """\
package com.acme.audit

import java.sql.Connection

class AuditLogSafeDAO(private val conn: Connection) {
    private val allowedSortColumns = mapOf(
        "time" to "created_at",
        "event" to "event_type",
        "severity" to "severity_level"
    )

    fun fetchRecent(actor: String, sortKey: String): Int {
        val safeCol = allowedSortColumns[sortKey] ?: "created_at"
        val query = "SELECT COUNT(*) FROM audit_events WHERE actor = ? ORDER BY $safeCol"
        conn.prepareStatement(query).use { ps ->
            ps.setString(1, actor)
            ps.executeQuery().use { rs ->
                return if (rs.next()) rs.getInt(1) else 0
            }
        }
    }
}
""",
    ),
    # --- OS Command Injection (CWE-78) ---
    (
        "ktor_image_convert_cmdi",
        "CWE-78",
        "cmdi",
        "Ktor shell invocation for image conversion",
        """\
package com.acme.media

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.imageConvertRoute() {
    post("/media/resize") {
        val filename = call.request.queryParameters["file"] ?: "sample.png"
        val proc = ProcessBuilder("/bin/sh", "-c", "convert /srv/uploads/$filename -resize 512x512 /srv/out/$filename")
            .redirectErrorStream(true)
            .start()
        val output = proc.inputStream.bufferedReader().readText()
        call.respondText(output)
    }
}
""",
        """\
package com.acme.media

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

private val SAFE_IMAGE_NAME = Regex("^[A-Za-z0-9_-]{1,64}\\\\.(png|jpg)$")

fun Route.imageConvertSafeRoute() {
    post("/media/resize") {
        val filename = call.request.queryParameters["file"] ?: ""
        if (!SAFE_IMAGE_NAME.matches(filename)) {
            call.respond(HttpStatusCode.BadRequest, "invalid filename")
            return@post
        }
        val proc = ProcessBuilder("convert", "--", "/srv/uploads/$filename", "-resize", "512x512", "/srv/out/$filename")
            .redirectErrorStream(true)
            .start()
        val output = proc.inputStream.bufferedReader().readText()
        call.respondText(output)
    }
}
""",
    ),
    (
        "spring_network_diag_cmdi",
        "CWE-78",
        "cmdi",
        "Spring Boot Runtime.exec ping diagnostic",
        """\
package com.acme.ops

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class NetworkDiagController {
    @GetMapping("/ops/ping")
    fun pingHost(@RequestParam host: String): String {
        val cmd = arrayOf("/bin/sh", "-c", "ping -c 1 $host")
        val process = Runtime.getRuntime().exec(cmd)
        return process.inputStream.bufferedReader().use { it.readText() }
    }
}
""",
        """\
package com.acme.ops

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class NetworkDiagSafeController {
    private val ipv4Regex = Regex("^((25[0-5]|2[0-4]\\\\d|[01]?\\\\d\\\\d?)\\\\.){3}(25[0-5]|2[0-4]\\\\d|[01]?\\\\d\\\\d?)$")

    @GetMapping("/ops/ping")
    fun pingHost(@RequestParam host: String): String {
        require(ipv4Regex.matches(host)) { "Invalid IPv4 target" }
        val process = ProcessBuilder("ping", "-c", "1", "--", host).start()
        return process.inputStream.bufferedReader().use { it.readText() }
    }
}
""",
    ),
    (
        "jvm_archive_worker_cmdi",
        "CWE-78",
        "cmdi",
        "Background archive builder shell execution",
        """\
package com.acme.backup

class ArchiveWorker {
    fun bundleTenant(tenantSlug: String): Int {
        val command = "tar -czf /var/backups/$tenantSlug.tar.gz /var/tenants/$tenantSlug"
        val process = ProcessBuilder("bash", "-c", command).start()
        return process.waitFor()
    }
}
""",
        """\
package com.acme.backup

class ArchiveSafeWorker {
    private val slugPattern = Regex("^[a-z0-9-]{2,40}$")

    fun bundleTenant(tenantSlug: String): Int {
        require(slugPattern.matches(tenantSlug)) { "Unsafe tenant slug" }
        val process = ProcessBuilder(
            "tar", "-czf", "/var/backups/$tenantSlug.tar.gz",
            "-C", "/var/tenants", "--", tenantSlug
        ).start()
        return process.waitFor()
    }
}
""",
    ),
    (
        "ktor_git_log_cmdi",
        "CWE-78",
        "cmdi",
        "Ktor git changelog command injection",
        """\
package com.acme.scm

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.gitChangelogRoute() {
    get("/scm/changelog") {
        val branch = call.request.queryParameters["branch"] ?: "main"
        val p = Runtime.getRuntime().exec(arrayOf("sh", "-c", "git -C /srv/repo log -n 20 $branch"))
        call.respondText(p.inputStream.bufferedReader().readText())
    }
}
""",
        """\
package com.acme.scm

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.gitChangelogSafeRoute() {
    val allowedBranches = setOf("main", "release", "staging")
    get("/scm/changelog") {
        val branch = call.request.queryParameters["branch"] ?: "main"
        if (branch !in allowedBranches) {
            call.respond(HttpStatusCode.Forbidden, "branch not allowed")
            return@get
        }
        val p = ProcessBuilder("git", "-C", "/srv/repo", "log", "-n", "20", branch).start()
        call.respondText(p.inputStream.bufferedReader().readText())
    }
}
""",
    ),
    (
        "spring_pdf_render_cmdi",
        "CWE-78",
        "cmdi",
        "Spring PDF report shell wrapper",
        """\
package com.acme.reports

import org.springframework.stereotype.Service

@Service
class PdfRenderService {
    fun renderInvoice(invoiceRef: String): ByteArray {
        val shellCmd = "wkhtmltopdf https://internal.local/invoice/$invoiceRef /tmp/$invoiceRef.pdf"
        val proc = Runtime.getRuntime().exec(arrayOf("/bin/sh", "-c", shellCmd))
        proc.waitFor()
        return java.io.File("/tmp/$invoiceRef.pdf").readBytes()
    }
}
""",
        """\
package com.acme.reports

import org.springframework.stereotype.Service
import java.io.File

@Service
class PdfRenderSafeService {
    private val invoiceIdPattern = Regex("^INV-[0-9]{6,10}$")

    fun renderInvoice(invoiceRef: String): ByteArray {
        require(invoiceIdPattern.matches(invoiceRef)) { "Invalid invoice reference" }
        val outFile = File("/tmp", "$invoiceRef.pdf")
        val proc = ProcessBuilder(
            "wkhtmltopdf",
            "https://internal.local/invoice/$invoiceRef",
            outFile.absolutePath
        ).start()
        proc.waitFor()
        return outFile.readBytes()
    }
}
""",
    ),
    # --- Path Traversal & ZipSlip (CWE-22) ---
    (
        "ktor_document_download_pathtraver",
        "CWE-22",
        "pathtraver",
        "Ktor file download path traversal",
        """\
package com.acme.docs

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.File

fun Route.documentDownloadRoute() {
    get("/docs/download") {
        val requested = call.request.queryParameters["name"] ?: ""
        val target = File("/srv/documents/$requested")
        call.respondBytes(target.readBytes())
    }
}
""",
        """\
package com.acme.docs

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.File

fun Route.documentDownloadSafeRoute() {
    val baseDir = File("/srv/documents").canonicalFile
    get("/docs/download") {
        val requested = call.request.queryParameters["name"] ?: ""
        val candidate = File(baseDir, requested).canonicalFile
        if (!candidate.path.startsWith(baseDir.path + File.separator)) {
            call.respond(HttpStatusCode.Forbidden, "invalid path")
            return@get
        }
        call.respondBytes(candidate.readBytes())
    }
}
""",
    ),
    (
        "spring_avatar_path_pathtraver",
        "CWE-22",
        "pathtraver",
        "Spring avatar endpoint Files.readAllBytes traversal",
        """\
package com.acme.profile

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.nio.file.Files
import java.nio.file.Paths

@RestController
class AvatarController {
    @GetMapping("/avatars")
    fun loadAvatar(@RequestParam file: String): ByteArray {
        val p = Paths.get("/var/data/avatars", file)
        return Files.readAllBytes(p)
    }
}
""",
        """\
package com.acme.profile

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.nio.file.Files
import java.nio.file.Paths

@RestController
class AvatarSafeController {
    private val avatarRoot = Paths.get("/var/data/avatars").toAbsolutePath().normalize()

    @GetMapping("/avatars")
    fun loadAvatar(@RequestParam file: String): ByteArray {
        val resolved = avatarRoot.resolve(file).normalize()
        if (!resolved.startsWith(avatarRoot)) {
            throw SecurityException("Path escapes avatar directory")
        }
        return Files.readAllBytes(resolved)
    }
}
""",
    ),
    (
        "jvm_zip_slip_extractor",
        "CWE-22",
        "pathtraver",
        "JVM ZipInputStream ZipSlip extraction",
        """\
package com.acme.plugins

import java.io.File
import java.io.InputStream
import java.util.zip.ZipInputStream

class PluginZipExtractor {
    fun unpack(archiveStream: InputStream, destDir: File) {
        ZipInputStream(archiveStream).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                val outFile = File(destDir, entry.name)
                if (!entry.isDirectory) {
                    outFile.parentFile?.mkdirs()
                    outFile.writeBytes(zis.readBytes())
                }
                entry = zis.nextEntry
            }
        }
    }
}
""",
        """\
package com.acme.plugins

import java.io.File
import java.io.InputStream
import java.util.zip.ZipInputStream

class PluginZipSafeExtractor {
    fun unpack(archiveStream: InputStream, destDir: File) {
        val canonicalDest = destDir.canonicalFile
        ZipInputStream(archiveStream).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                val outFile = File(canonicalDest, entry.name).canonicalFile
                if (!outFile.path.startsWith(canonicalDest.path + File.separator)) {
                    throw SecurityException("ZipSlip entry blocked: ${entry.name}")
                }
                if (!entry.isDirectory) {
                    outFile.parentFile?.mkdirs()
                    outFile.writeBytes(zis.readBytes())
                }
                entry = zis.nextEntry
            }
        }
    }
}
""",
    ),
    (
        "android_backup_provider_pathtraver",
        "CWE-22",
        "pathtraver",
        "Android ContentProvider file path traversal",
        """\
package com.acme.mobile

import android.content.Context
import android.content.Intent
import java.io.File

class BackupFileLoader(private val context: Context) {
    fun readBackup(intent: Intent): String {
        val relative = intent.getStringExtra("backup_file") ?: "latest.txt"
        val file = File(context.filesDir, relative)
        return file.readText()
    }
}
""",
        """\
package com.acme.mobile

import android.content.Context
import android.content.Intent
import java.io.File

class BackupFileSafeLoader(private val context: Context) {
    fun readBackup(intent: Intent): String {
        val relative = intent.getStringExtra("backup_file") ?: "latest.txt"
        val base = context.filesDir.canonicalFile
        val candidate = File(base, relative).canonicalFile
        require(candidate.path.startsWith(base.path + File.separator)) { "Blocked traversal" }
        return candidate.readText()
    }
}
""",
    ),
    (
        "ktor_template_loader_pathtraver",
        "CWE-22",
        "pathtraver",
        "Ktor theme template reader path traversal",
        """\
package com.acme.ui

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.nio.file.Files
import java.nio.file.Paths

fun Route.themeLoaderRoute() {
    get("/ui/theme") {
        val theme = call.request.queryParameters["theme"] ?: "default.css"
        val content = Files.readString(Paths.get("/opt/themes").resolve(theme))
        call.respondText(content)
    }
}
""",
        """\
package com.acme.ui

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.nio.file.Files
import java.nio.file.Paths

fun Route.themeLoaderSafeRoute() {
    val allowedThemes = mapOf(
        "light" to "light.css",
        "dark" to "dark.css",
        "high-contrast" to "hc.css"
    )
    get("/ui/theme") {
        val key = call.request.queryParameters["theme"] ?: "light"
        val fileName = allowedThemes[key] ?: "light.css"
        val content = Files.readString(Paths.get("/opt/themes", fileName))
        call.respondText(content)
    }
}
""",
    ),
    # --- Cross-Site Scripting (CWE-79) ---
    (
        "ktor_profile_banner_xss",
        "CWE-79",
        "xss",
        "Ktor reflected HTML response XSS",
        """\
package com.acme.web

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.profileBannerRoute() {
    get("/profile/banner") {
        val displayName = call.request.queryParameters["name"] ?: "Guest"
        val html = "<html><body><h1>Welcome back, $displayName!</h1></body></html>"
        call.respondText(html, ContentType.Text.Html)
    }
}
""",
        """\
package com.acme.web

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

private fun escapeHtml(raw: String): String =
    raw.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\\"", "&quot;")
        .replace("'", "&#39;")

fun Route.profileBannerSafeRoute() {
    get("/profile/banner") {
        val displayName = escapeHtml(call.request.queryParameters["name"] ?: "Guest")
        val html = "<html><body><h1>Welcome back, $displayName!</h1></body></html>"
        call.respondText(html, ContentType.Text.Html)
    }
}
""",
    ),
    (
        "spring_search_result_xss",
        "CWE-79",
        "xss",
        "Spring RestController reflected HTML XSS",
        """\
package com.acme.search

import org.springframework.http.MediaType
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class SearchResultController {
    @GetMapping("/search", produces = [MediaType.TEXT_HTML_VALUE])
    fun renderResults(@RequestParam q: String): String {
        return "<section><h2>Results for: $q</h2></section>"
    }
}
""",
        """\
package com.acme.search

import org.springframework.http.MediaType
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import org.springframework.web.util.HtmlUtils

@RestController
class SearchResultSafeController {
    @GetMapping("/search", produces = [MediaType.TEXT_HTML_VALUE])
    fun renderResults(@RequestParam q: String): String {
        val escaped = HtmlUtils.htmlEscape(q)
        return "<section><h2>Results for: $escaped</h2></section>"
    }
}
""",
    ),
    (
        "android_support_webview_xss",
        "CWE-79",
        "xss",
        "Android WebView loadData with untrusted message and JS enabled",
        """\
package com.acme.support

import android.content.Intent
import android.webkit.WebView

class SupportPortalWebView {
    fun displayTicket(webView: WebView, intent: Intent) {
        val body = intent.getStringExtra("ticket_body") ?: ""
        webView.settings.javaScriptEnabled = true
        webView.loadData("<html><body><div class='msg'>$body</div></body></html>", "text/html", "UTF-8")
    }
}
""",
        """\
package com.acme.support

import android.content.Intent
import android.text.TextUtils
import android.webkit.WebView

class SupportPortalSafeWebView {
    fun displayTicket(webView: WebView, intent: Intent) {
        val body = TextUtils.htmlEncode(intent.getStringExtra("ticket_body") ?: "")
        webView.settings.javaScriptEnabled = false
        webView.settings.allowFileAccess = false
        webView.loadData("<html><body><div class='msg'>$body</div></body></html>", "text/html", "UTF-8")
    }
}
""",
    ),
    (
        "ktor_error_page_xss",
        "CWE-79",
        "xss",
        "Ktor error page echoing unescaped header in HTML",
        """\
package com.acme.gateway

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.errorEchoRoute() {
    get("/status/check") {
        val traceId = call.request.headers["X-Trace-Id"] ?: "none"
        call.respondText("<p>Trace lookup failed for $traceId</p>", ContentType.Text.Html)
    }
}
""",
        """\
package com.acme.gateway

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.errorEchoSafeRoute() {
    val traceRegex = Regex("^[a-f0-9-]{8,36}$")
    get("/status/check") {
        val raw = call.request.headers["X-Trace-Id"] ?: "none"
        val safeId = if (traceRegex.matches(raw)) raw else "invalid"
        call.respondText("Trace lookup failed for $safeId", ContentType.Text.Plain)
    }
}
""",
    ),
    # --- SSRF (CWE-918) ---
    (
        "ktor_webhook_ssrf",
        "CWE-918",
        "ssrf",
        "Ktor outbound HTTP client webhook fetch SSRF",
        """\
package com.acme.webhooks

import io.ktor.client.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.webhookDispatchRoute(httpClient: HttpClient) {
    post("/webhooks/test") {
        val callbackUrl = call.request.queryParameters["url"] ?: ""
        val resp = httpClient.get(callbackUrl)
        call.respondText(resp.bodyAsText())
    }
}
""",
        """\
package com.acme.webhooks

import io.ktor.client.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.net.URI

fun Route.webhookDispatchSafeRoute(httpClient: HttpClient) {
    val allowedHosts = setOf("hooks.slack.com", "api.pagerduty.com")
    post("/webhooks/test") {
        val callbackUrl = call.request.queryParameters["url"] ?: ""
        val uri = URI(callbackUrl)
        if (uri.scheme != "https" || uri.host !in allowedHosts) {
            call.respond(HttpStatusCode.Forbidden, "disallowed webhook host")
            return@post
        }
        val resp = httpClient.get(uri.toString())
        call.respondText(resp.bodyAsText())
    }
}
""",
    ),
    (
        "spring_link_preview_ssrf",
        "CWE-918",
        "ssrf",
        "Spring URL.openConnection SSRF",
        """\
package com.acme.preview

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.net.URL

@RestController
class LinkPreviewController {
    @GetMapping("/preview")
    fun fetchSnippet(@RequestParam target: String): String {
        val conn = URL(target).openConnection()
        return conn.getInputStream().bufferedReader().use { it.readText().take(500) }
    }
}
""",
        """\
package com.acme.preview

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.net.HttpURLConnection
import java.net.InetAddress
import java.net.URI

@RestController
class LinkPreviewSafeController {
    @GetMapping("/preview")
    fun fetchSnippet(@RequestParam target: String): String {
        val uri = URI(target)
        require(uri.scheme == "https") { "HTTPS required" }
        val addr = InetAddress.getByName(uri.host)
        require(!addr.isAnyLocalAddress && !addr.isLoopbackAddress && !addr.isSiteLocalAddress) {
            "Internal network address blocked"
        }
        val conn = uri.toURL().openConnection() as HttpURLConnection
        conn.instanceFollowRedirects = false
        return conn.inputStream.bufferedReader().use { it.readText().take(500) }
    }
}
""",
    ),
    (
        "okhttp_avatar_import_ssrf",
        "CWE-918",
        "ssrf",
        "OkHttp user-supplied avatar URL import SSRF",
        """\
package com.acme.media

import okhttp3.OkHttpClient
import okhttp3.Request

class AvatarImportService(private val client: OkHttpClient) {
    fun downloadRemoteAvatar(avatarUrl: String): ByteArray {
        val request = Request.Builder().url(avatarUrl).build()
        client.newCall(request).execute().use { response ->
            return response.body?.bytes() ?: ByteArray(0)
        }
    }
}
""",
        """\
package com.acme.media

import okhttp3.OkHttpClient
import okhttp3.Request

class AvatarImportSafeService(private val client: OkHttpClient) {
    private val assetIdRegex = Regex("^[a-f0-9]{16,64}\\\\.png$")

    fun downloadRemoteAvatar(assetId: String): ByteArray {
        require(assetIdRegex.matches(assetId)) { "Invalid CDN asset ID" }
        val fixedUrl = "https://cdn.example.com/avatars/$assetId"
        val request = Request.Builder().url(fixedUrl).build()
        client.newCall(request).execute().use { response ->
            return response.body?.bytes() ?: ByteArray(0)
        }
    }
}
""",
    ),
    (
        "jvm_oauth_metadata_ssrf",
        "CWE-918",
        "ssrf",
        "Java HttpClient fetching arbitrary OIDC issuer URL",
        """\
package com.acme.sso

import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

class OAuthMetadataFetcher {
    private val http = HttpClient.newHttpClient()

    fun fetchDiscovery(issuerUrl: String): String {
        val req = HttpRequest.newBuilder(URI.create("$issuerUrl/.well-known/openid-configuration"))
            .GET()
            .build()
        return http.send(req, HttpResponse.BodyHandlers.ofString()).body()
    }
}
""",
        """\
package com.acme.sso

import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

class OAuthMetadataSafeFetcher {
    private val http = HttpClient.newHttpClient()
    private val trustedIssuers = mapOf(
        "google" to "https://accounts.google.com/.well-known/openid-configuration",
        "okta" to "https://acme.okta.com/.well-known/openid-configuration"
    )

    fun fetchDiscovery(providerKey: String): String {
        val endpoint = trustedIssuers[providerKey] ?: error("Unknown OIDC provider")
        val req = HttpRequest.newBuilder(URI.create(endpoint)).GET().build()
        return http.send(req, HttpResponse.BodyHandlers.ofString()).body()
    }
}
""",
    ),
    # --- Unsafe Deserialization (CWE-502) ---
    (
        "spring_session_restore_deser",
        "CWE-502",
        "deser",
        "Spring ObjectInputStream deserialization of untrusted cookie",
        """\
package com.acme.session

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import java.io.ByteArrayInputStream
import java.io.ObjectInputStream
import java.util.Base64

@RestController
class SessionRestoreController {
    @PostMapping("/session/restore")
    fun restore(@RequestBody encoded: String): String {
        val raw = Base64.getDecoder().decode(encoded)
        ObjectInputStream(ByteArrayInputStream(raw)).use { ois ->
            val obj = ois.readObject()
            return obj.toString()
        }
    }
}
""",
        """\
package com.acme.session

import com.fasterxml.jackson.databind.ObjectMapper
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class SessionState(val userId: String, val role: String)

@RestController
class SessionRestoreSafeController(private val mapper: ObjectMapper) {
    @PostMapping("/session/restore")
    fun restore(@RequestBody jsonBody: String): SessionState {
        return mapper.readValue(jsonBody, SessionState::class.java)
    }
}
""",
    ),
    (
        "ktor_job_queue_deser",
        "CWE-502",
        "deser",
        "Ktor ObjectInputStream deserialization without filter",
        """\
package com.acme.jobs

import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.ByteArrayInputStream
import java.io.ObjectInputStream

fun Route.jobImportRoute() {
    post("/jobs/import") {
        val payload = call.receive<ByteArray>()
        val job = ObjectInputStream(ByteArrayInputStream(payload)).use { it.readObject() }
        call.respondText("queued: $job")
    }
}
""",
        """\
package com.acme.jobs

import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.ByteArrayInputStream
import java.io.ObjectInputFilter
import java.io.ObjectInputStream

fun Route.jobImportSafeRoute() {
    post("/jobs/import") {
        val payload = call.receive<ByteArray>()
        val job = ObjectInputStream(ByteArrayInputStream(payload)).use { ois ->
            ois.objectInputFilter = ObjectInputFilter.Config.createFilter("com.acme.jobs.JobSpec;!*")
            ois.readObject()
        }
        call.respondText("queued: $job")
    }
}
""",
    ),
    (
        "jackson_default_typing_deser",
        "CWE-502",
        "deser",
        "Jackson ObjectMapper enableDefaultTyping polymorphic RCE",
        """\
package com.acme.cache

import com.fasterxml.jackson.databind.ObjectMapper

class CacheDeserializer {
    private val mapper = ObjectMapper().apply {
        enableDefaultTyping()
    }

    fun decodeEntry(rawJson: String): Any {
        return mapper.readValue(rawJson, Any::class.java)
    }
}
""",
        """\
package com.acme.cache

import com.fasterxml.jackson.databind.ObjectMapper

data class CacheItem(val key: String, val ttlSeconds: Long)

class CacheSafeDeserializer {
    private val mapper = ObjectMapper()

    fun decodeEntry(rawJson: String): CacheItem {
        return mapper.readValue(rawJson, CacheItem::class.java)
    }
}
""",
    ),
    (
        "snakeyaml_config_deser",
        "CWE-502",
        "deser",
        "SnakeYAML default constructor unsafe object instantiation",
        """\
package com.acme.config

import org.yaml.snakeyaml.Yaml

class PipelineConfigLoader {
    fun parseWorkflow(untrustedYaml: String): Any {
        val yaml = Yaml()
        return yaml.load(untrustedYaml)
    }
}
""",
        """\
package com.acme.config

import org.yaml.snakeyaml.LoaderOptions
import org.yaml.snakeyaml.Yaml
import org.yaml.snakeyaml.constructor.SafeConstructor

class PipelineConfigSafeLoader {
    fun parseWorkflow(untrustedYaml: String): Any {
        val yaml = Yaml(SafeConstructor(LoaderOptions()))
        return yaml.load(untrustedYaml)
    }
}
""",
    ),
    # --- XXE (CWE-611) ---
    (
        "spring_invoice_xxe",
        "CWE-611",
        "xxe",
        "Spring XML invoice DocumentBuilderFactory XXE",
        """\
package com.acme.xml

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import org.xml.sax.InputSource
import java.io.StringReader
import javax.xml.parsers.DocumentBuilderFactory

@RestController
class InvoiceXmlController {
    @PostMapping("/invoices/xml")
    fun parseInvoice(@RequestBody xmlBody: String): String {
        val dbf = DocumentBuilderFactory.newInstance()
        val doc = dbf.newDocumentBuilder().parse(InputSource(StringReader(xmlBody)))
        return doc.documentElement.textContent
    }
}
""",
        """\
package com.acme.xml

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import org.xml.sax.InputSource
import java.io.StringReader
import javax.xml.XMLConstants
import javax.xml.parsers.DocumentBuilderFactory

@RestController
class InvoiceXmlSafeController {
    @PostMapping("/invoices/xml")
    fun parseInvoice(@RequestBody xmlBody: String): String {
        val dbf = DocumentBuilderFactory.newInstance().apply {
            setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
            setFeature("http://xml.org/sax/features/external-general-entities", false)
            setFeature("http://xml.org/sax/features/external-parameter-entities", false)
            isExpandEntityReferences = false
        }
        val doc = dbf.newDocumentBuilder().parse(InputSource(StringReader(xmlBody)))
        return doc.documentElement.textContent
    }
}
""",
    ),
    (
        "ktor_sax_feed_xxe",
        "CWE-611",
        "xxe",
        "Ktor SAXParserFactory XXE",
        """\
package com.acme.feeds

import org.xml.sax.InputSource
import org.xml.sax.helpers.DefaultHandler
import java.io.StringReader
import javax.xml.parsers.SAXParserFactory

class FeedParserService {
    fun ingestRss(rssPayload: String) {
        val spf = SAXParserFactory.newInstance()
        val parser = spf.newSAXParser()
        parser.parse(InputSource(StringReader(rssPayload)), DefaultHandler())
    }
}
""",
        """\
package com.acme.feeds

import org.xml.sax.InputSource
import org.xml.sax.helpers.DefaultHandler
import java.io.StringReader
import javax.xml.XMLConstants
import javax.xml.parsers.SAXParserFactory

class FeedParserSafeService {
    fun ingestRss(rssPayload: String) {
        val spf = SAXParserFactory.newInstance().apply {
            setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
            setFeature("http://xml.org/sax/features/external-general-entities", false)
            setFeature("http://xml.org/sax/features/external-parameter-entities", false)
        }
        val parser = spf.newSAXParser()
        parser.parse(InputSource(StringReader(rssPayload)), DefaultHandler())
    }
}
""",
    ),
    (
        "jvm_saml_transformer_xxe",
        "CWE-611",
        "xxe",
        "TransformerFactory XML stylesheet/DTD XXE",
        """\
package com.acme.saml

import java.io.StringReader
import java.io.StringWriter
import javax.xml.transform.TransformerFactory
import javax.xml.transform.stream.StreamResult
import javax.xml.transform.stream.StreamSource

class SamlTransformService {
    fun canonicalize(xmlText: String): String {
        val tf = TransformerFactory.newInstance()
        val writer = StringWriter()
        tf.newTransformer().transform(StreamSource(StringReader(xmlText)), StreamResult(writer))
        return writer.toString()
    }
}
""",
        """\
package com.acme.saml

import java.io.StringReader
import java.io.StringWriter
import javax.xml.XMLConstants
import javax.xml.transform.TransformerFactory
import javax.xml.transform.stream.StreamResult
import javax.xml.transform.stream.StreamSource

class SamlTransformSafeService {
    fun canonicalize(xmlText: String): String {
        val tf = TransformerFactory.newInstance().apply {
            setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")
            setAttribute(XMLConstants.ACCESS_EXTERNAL_STYLESHEET, "")
        }
        val writer = StringWriter()
        tf.newTransformer().transform(StreamSource(StringReader(xmlText)), StreamResult(writer))
        return writer.toString()
    }
}
""",
    ),
    # --- Weak Crypto & TLS (CWE-327 / CWE-295) ---
    (
        "jvm_aes_ecb_cipher",
        "CWE-327",
        "crypto",
        "AES/ECB mode encryption lacking IV and authentication",
        """\
package com.acme.crypto

import javax.crypto.Cipher
import javax.crypto.spec.SecretKeySpec

class TokenCipher {
    fun encryptToken(secretKey: ByteArray, plaintext: ByteArray): ByteArray {
        val cipher = Cipher.getInstance("AES/ECB/PKCS5Padding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(secretKey, "AES"))
        return cipher.doFinal(plaintext)
    }
}
""",
        """\
package com.acme.crypto

import java.security.SecureRandom
import javax.crypto.Cipher
import javax.crypto.spec.GCMParameterSpec
import javax.crypto.spec.SecretKeySpec

class TokenSafeCipher {
    fun encryptToken(secretKey: ByteArray, plaintext: ByteArray): Pair<ByteArray, ByteArray> {
        val iv = ByteArray(12).also { SecureRandom().nextBytes(it) }
        val cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(secretKey, "AES"), GCMParameterSpec(128, iv))
        return iv to cipher.doFinal(plaintext)
    }
}
""",
    ),
    (
        "android_des_vault_crypto",
        "CWE-327",
        "crypto",
        "Broken DES cipher in Android vault helper",
        """\
package com.acme.vault

import javax.crypto.Cipher
import javax.crypto.spec.SecretKeySpec

class LegacyVaultCrypto {
    fun sealRecord(keyBytes: ByteArray, data: ByteArray): ByteArray {
        val cipher = Cipher.getInstance("DES/ECB/PKCS5Padding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(keyBytes, "DES"))
        return cipher.doFinal(data)
    }
}
""",
        """\
package com.acme.vault

import java.security.SecureRandom
import javax.crypto.Cipher
import javax.crypto.spec.GCMParameterSpec
import javax.crypto.spec.SecretKeySpec

class ModernVaultCrypto {
    fun sealRecord(keyBytes: ByteArray, data: ByteArray): ByteArray {
        val nonce = ByteArray(12).also { SecureRandom().nextBytes(it) }
        val cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(keyBytes, "AES"), GCMParameterSpec(128, nonce))
        return nonce + cipher.doFinal(data)
    }
}
""",
    ),
    (
        "android_trust_all_certs",
        "CWE-295",
        "crypto",
        "X509TrustManager accepting all TLS certificates",
        """\
package com.acme.net

import java.security.SecureRandom
import java.security.cert.X509Certificate
import javax.net.ssl.SSLContext
import javax.net.ssl.TrustManager
import javax.net.ssl.X509TrustManager

class InsecureTlsFactory {
    fun buildSslContext(): SSLContext {
        val trustAll = arrayOf<TrustManager>(object : X509TrustManager {
            override fun checkClientTrusted(chain: Array<X509Certificate>?, authType: String?) {}
            override fun checkServerTrusted(chain: Array<X509Certificate>?, authType: String?) {}
            override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
        })
        return SSLContext.getInstance("TLS").apply {
            init(null, trustAll, SecureRandom())
        }
    }
}
""",
        """\
package com.acme.net

import java.security.KeyStore
import javax.net.ssl.SSLContext
import javax.net.ssl.TrustManagerFactory

class StrictTlsFactory {
    fun buildSslContext(): SSLContext {
        val tmf = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
        tmf.init(null as KeyStore?)
        return SSLContext.getInstance("TLSv1.3").apply {
            init(null, tmf.trustManagers, null)
        }
    }
}
""",
    ),
    (
        "android_hostname_verifier_bypass",
        "CWE-295",
        "crypto",
        "HostnameVerifier unconditionally returning true",
        """\
package com.acme.net

import javax.net.ssl.HostnameVerifier
import javax.net.ssl.HttpsURLConnection
import java.net.URL

class PermissiveHttpClient {
    fun openEndpoint(endpoint: URL): HttpsURLConnection {
        val conn = endpoint.openConnection() as HttpsURLConnection
        conn.hostnameVerifier = HostnameVerifier { _, _ -> true }
        return conn
    }
}
""",
        """\
package com.acme.net

import javax.net.ssl.HttpsURLConnection
import java.net.URL

class VerifiedHttpClient {
    fun openEndpoint(endpoint: URL): HttpsURLConnection {
        val conn = endpoint.openConnection() as HttpsURLConnection
        conn.hostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier()
        return conn
    }
}
""",
    ),
    (
        "android_webview_ssl_proceed",
        "CWE-295",
        "crypto",
        "Android WebViewClient ignoring TLS errors via handler.proceed()",
        """\
package com.acme.browser

import android.net.http.SslError
import android.webkit.SslErrorHandler
import android.webkit.WebView
import android.webkit.WebViewClient

class InsecureWebViewClient : WebViewClient() {
    override fun onReceivedSslError(view: WebView?, handler: SslErrorHandler?, error: SslError?) {
        handler?.proceed()
    }
}
""",
        """\
package com.acme.browser

import android.net.http.SslError
import android.webkit.SslErrorHandler
import android.webkit.WebView
import android.webkit.WebViewClient

class StrictWebViewClient : WebViewClient() {
    override fun onReceivedSslError(view: WebView?, handler: SslErrorHandler?, error: SslError?) {
        handler?.cancel()
    }
}
""",
    ),
    # --- Weak Hash & Weak PRNG (CWE-328 / CWE-338) ---
    (
        "spring_md5_password_hash",
        "CWE-328",
        "hash",
        "MD5 unsalted password hashing",
        """\
package com.acme.auth

import java.security.MessageDigest

class PasswordHasher {
    fun hashPassword(password: String): String {
        val md = MessageDigest.getInstance("MD5")
        val digest = md.digest(password.toByteArray(Charsets.UTF_8))
        return digest.joinToString("") { "%02x".format(it) }
    }
}
""",
        """\
package com.acme.auth

import javax.crypto.SecretKeyFactory
import javax.crypto.spec.PBEKeySpec

class PasswordSafeHasher {
    fun hashPassword(password: String, salt: ByteArray): ByteArray {
        val spec = PBEKeySpec(password.toCharArray(), salt, 310_000, 256)
        val factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
        return factory.generateSecret(spec).encoded
    }
}
""",
    ),
    (
        "ktor_sha1_token_digest",
        "CWE-328",
        "hash",
        "SHA-1 digest used for API credential hashing",
        """\
package com.acme.tokens

import java.security.MessageDigest

class ApiKeyDigestService {
    fun computeFingerprint(apiKey: String): ByteArray {
        val sha1 = MessageDigest.getInstance("SHA-1")
        return sha1.digest(apiKey.toByteArray())
    }
}
""",
        """\
package com.acme.tokens

import java.security.MessageDigest

class ApiKeySafeDigestService {
    fun computeFingerprint(apiKey: String): ByteArray {
        val sha256 = MessageDigest.getInstance("SHA-256")
        return sha256.digest(apiKey.toByteArray())
    }
}
""",
    ),
    (
        "jvm_insecure_random_token",
        "CWE-338",
        "weakrand",
        "java.util.Random used for password reset token generation",
        """\
package com.acme.recovery

import java.util.Random

class ResetTokenGenerator {
    private val rng = Random()

    fun nextResetCode(): String {
        val partA = rng.nextLong().toString(16)
        val partB = rng.nextLong().toString(16)
        return "$partA-$partB"
    }
}
""",
        """\
package com.acme.recovery

import java.security.SecureRandom
import java.util.Base64

class ResetTokenSafeGenerator {
    private val rng = SecureRandom()

    fun nextResetCode(): String {
        val bytes = ByteArray(32)
        rng.nextBytes(bytes)
        return Base64.getUrlEncoder().withoutPadding().encodeToString(bytes)
    }
}
""",
    ),
    # --- Open Redirect (CWE-601) ---
    (
        "ktor_login_open_redirect",
        "CWE-601",
        "redirect",
        "Ktor unvalidated post-login open redirect",
        """\
package com.acme.auth

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.loginCallbackRoute() {
    get("/auth/callback") {
        val nextUrl = call.request.queryParameters["next"] ?: "/dashboard"
        call.respondRedirect(nextUrl)
    }
}
""",
        """\
package com.acme.auth

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.loginCallbackSafeRoute() {
    get("/auth/callback") {
        val nextUrl = call.request.queryParameters["next"] ?: "/dashboard"
        val safePath = if (nextUrl.startsWith("/") && !nextUrl.startsWith("//")) nextUrl else "/dashboard"
        call.respondRedirect(safePath)
    }
}
""",
    ),
    (
        "spring_sso_open_redirect",
        "CWE-601",
        "redirect",
        "Spring MVC redirect view injection",
        """\
package com.acme.sso

import org.springframework.stereotype.Controller
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam

@Controller
class SsoReturnController {
    @GetMapping("/sso/complete")
    fun completeLogin(@RequestParam returnTo: String): String {
        return "redirect:$returnTo"
    }
}
""",
        """\
package com.acme.sso

import org.springframework.stereotype.Controller
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam

@Controller
class SsoReturnSafeController {
    private val allowedTargets = mapOf(
        "home" to "/app/home",
        "billing" to "/app/billing",
        "settings" to "/app/settings"
    )

    @GetMapping("/sso/complete")
    fun completeLogin(@RequestParam targetKey: String): String {
        val destination = allowedTargets[targetKey] ?: "/app/home"
        return "redirect:$destination"
    }
}
""",
    ),
    # --- Hardcoded Secrets (CWE-798) ---
    (
        "ktor_jwt_hardcoded_secret",
        "CWE-798",
        "secrets",
        "Hardcoded JWT HMAC signing key",
        """\
package com.acme.security

import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

class JwtSigner {
    private val jwtSecret = "prod-jwt-signing-secret-9f8e7d6c5b4a3210fedcba9876543210"

    fun sign(payload: ByteArray): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(jwtSecret.toByteArray(), "HmacSHA256"))
        return mac.doFinal(payload)
    }
}
""",
        """\
package com.acme.security

import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

class JwtSafeSigner {
    private val jwtSecret: String = System.getenv("JWT_SIGNING_SECRET")
        ?: error("JWT_SIGNING_SECRET environment variable is required")

    fun sign(payload: ByteArray): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(jwtSecret.toByteArray(), "HmacSHA256"))
        return mac.doFinal(payload)
    }
}
""",
    ),
    (
        "spring_aws_hardcoded_creds",
        "CWE-798",
        "secrets",
        "Hardcoded AWS IAM access key and secret in Kotlin",
        """\
package com.acme.cloud

class AwsStorageConfig {
    val awsAccessKeyId = "AKIAIOSFODNN7EXAMPLE"
    val awsSecretAccessKey = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    val region = "us-east-1"
}
""",
        """\
package com.acme.cloud

class AwsStorageSafeConfig {
    val awsAccessKeyId: String = System.getenv("AWS_ACCESS_KEY_ID") ?: ""
    val awsSecretAccessKey: String = System.getenv("AWS_SECRET_ACCESS_KEY") ?: ""
    val region: String = System.getenv("AWS_REGION") ?: "us-east-1"
}
""",
    ),
    (
        "android_hardcoded_db_password",
        "CWE-798",
        "secrets",
        "Hardcoded database and Stripe API credentials",
        """\
package com.acme.payments

class BillingApiClient {
    private val billingApiKey = "acme_live_billing_api_key_99887766554433221100"
    private val dbPassword = "ProdBillingPassword!2026"

    fun authHeader(): String = "Bearer $billingApiKey"
}
""",
        """\
package com.acme.payments

class BillingApiSafeClient(private val secretProvider: (String) -> String) {
    fun authHeader(): String {
        val token = secretProvider("STRIPE_SECRET_KEY")
        return "Bearer $token"
    }
}
""",
    ),
    # --- Android / Platform Misconfig & Storage (CWE-732 / CWE-749 / CWE-532 / CWE-942) ---
    (
        "android_world_readable_prefs",
        "CWE-732",
        "misconfig",
        "Android MODE_WORLD_READABLE SharedPreferences for auth tokens",
        """\
package com.acme.mobile

import android.content.Context

class PreferencesTokenStore(private val context: Context) {
    @Suppress("DEPRECATION")
    fun saveSessionToken(token: String) {
        val prefs = context.getSharedPreferences("auth_state", Context.MODE_WORLD_READABLE)
        prefs.edit().putString("session_token", token).apply()
    }
}
""",
        """\
package com.acme.mobile

import android.content.Context
import androidx.security.crypto.EncryptedSharedPreferences
import androidx.security.crypto.MasterKey

class EncryptedTokenStore(private val context: Context) {
    fun saveSessionToken(token: String) {
        val masterKey = MasterKey.Builder(context)
            .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
            .build()
        val prefs = EncryptedSharedPreferences.create(
            context,
            "auth_state",
            masterKey,
            EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
            EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM
        )
        prefs.edit().putString("session_token", token).apply()
    }
}
""",
    ),
    (
        "android_webview_file_access",
        "CWE-200",
        "infoleak",
        "Android WebView allowUniversalAccessFromFileURLs enabled",
        """\
package com.acme.mobile

import android.webkit.WebView

class BridgeWebViewConfigurator {
    fun configure(webView: WebView, bridge: Any) {
        webView.settings.javaScriptEnabled = true
        webView.settings.allowFileAccess = true
        webView.settings.allowUniversalAccessFromFileURLs = true
        webView.addJavascriptInterface(bridge, "NativeBridge")
    }
}
""",
        """\
package com.acme.mobile

import android.webkit.WebView

class SafeWebViewConfigurator {
    fun configure(webView: WebView) {
        webView.settings.javaScriptEnabled = false
        webView.settings.allowFileAccess = false
        webView.settings.allowContentAccess = false
        webView.settings.allowUniversalAccessFromFileURLs = false
    }
}
""",
    ),
    (
        "android_log_sensitive_creds",
        "CWE-532",
        "logging",
        "Android Log.d leaking plaintext password and bearer token",
        """\
package com.acme.mobile

import android.util.Log

class AuthDebugLogger {
    fun recordLoginAttempt(username: String, password: String, accessToken: String) {
        Log.d("AuthService", "Login succeeded for user=$username password=$password token=$accessToken")
    }
}
""",
        """\
package com.acme.mobile

import android.util.Log

class AuthSafeLogger {
    fun recordLoginAttempt(userId: Long) {
        Log.i("AuthService", "Login succeeded for userId=$userId")
    }
}
""",
    ),
    (
        "spring_cors_wildcard_credentials",
        "CWE-942",
        "misconfig",
        "Spring CORS wildcard origin combined with allowCredentials=true",
        """\
package com.acme.web

import org.springframework.context.annotation.Configuration
import org.springframework.web.servlet.config.annotation.CorsRegistry
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer

@Configuration
class PermissiveCorsConfig : WebMvcConfigurer {
    override fun addCorsMappings(registry: CorsRegistry) {
        registry.addMapping("/api/**")
            .allowedOriginPatterns("*")
            .allowedMethods("GET", "POST", "PUT", "DELETE")
            .allowCredentials(true)
    }
}
""",
        """\
package com.acme.web

import org.springframework.context.annotation.Configuration
import org.springframework.web.servlet.config.annotation.CorsRegistry
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer

@Configuration
class StrictCorsConfig : WebMvcConfigurer {
    override fun addCorsMappings(registry: CorsRegistry) {
        registry.addMapping("/api/**")
            .allowedOrigins("https://app.example.com")
            .allowedMethods("GET", "POST")
            .allowCredentials(true)
    }
}
""",
    ),
    # --- Code Injection & ReDoS (CWE-94 / CWE-1333) ---
    (
        "jvm_script_engine_codei",
        "CWE-94",
        "codei",
        "JVM ScriptEngine eval on user-controlled expression",
        """\
package com.acme.rules

import javax.script.ScriptEngineManager

class RuleExpressionEvaluator {
    fun evaluateDiscount(userFormula: String): Any? {
        val engine = ScriptEngineManager().getEngineByName("nashorn")
        return engine.eval(userFormula)
    }
}
""",
        """\
package com.acme.rules

class RuleExpressionSafeEvaluator {
    fun evaluateDiscount(tier: String, subtotal: Double): Double = when (tier) {
        "GOLD" -> subtotal * 0.85
        "SILVER" -> subtotal * 0.92
        else -> subtotal
    }
}
""",
    ),
    (
        "ktor_regex_redos",
        "CWE-1333",
        "redos",
        "Catastrophic backtracking ReDoS regex on request input",
        """\
package com.acme.validation

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.couponValidateRoute() {
    val evilRegex = Regex("^([a-zA-Z0-9]+)+$")
    get("/coupons/check") {
        val code = call.request.queryParameters["code"] ?: ""
        call.respondText(evilRegex.matches(code).toString())
    }
}
""",
        """\
package com.acme.validation

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.couponValidateSafeRoute() {
    val linearRegex = Regex("^[a-zA-Z0-9]{1,32}$")
    get("/coupons/check") {
        val code = call.request.queryParameters["code"] ?: ""
        call.respondText((code.length <= 32 && linearRegex.matches(code)).toString())
    }
}
""",
    ),
    # --- Additional realistic Ktor / Spring / Android / JVM pairs (to reach 50 TP / 50 TN = 100 cases) ---
    (
        "ktor_cookie_missing_flags",
        "CWE-614",
        "securecookie",
        "Ktor session cookie missing Secure and HttpOnly flags",
        """\
package com.acme.auth

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.issueSessionCookieRoute() {
    post("/session/start") {
        val token = call.request.headers["X-Internal-Token"] ?: "tok"
        call.response.cookies.append(
            Cookie(name = "SID", value = token, secure = false, httpOnly = false)
        )
        call.respondText("ok")
    }
}
""",
        """\
package com.acme.auth

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.issueSessionCookieSafeRoute() {
    post("/session/start") {
        val token = call.request.headers["X-Internal-Token"] ?: "tok"
        call.response.cookies.append(
            Cookie(
                name = "SID",
                value = token,
                secure = true,
                httpOnly = true,
                extensions = mapOf("SameSite" to "Strict")
            )
        )
        call.respondText("ok")
    }
}
""",
    ),
    (
        "spring_cookie_insecure",
        "CWE-614",
        "securecookie",
        "Spring Servlet Cookie without secure and httpOnly flags",
        """\
package com.acme.auth

import jakarta.servlet.http.Cookie
import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RestController

@RestController
class CookieIssuerController {
    @PostMapping("/login/cookie")
    fun setAuthCookie(resp: HttpServletResponse, sessionVal: String) {
        val cookie = Cookie("AUTH_SESSION", sessionVal)
        cookie.isHttpOnly = false
        cookie.secure = false
        resp.addCookie(cookie)
    }
}
""",
        """\
package com.acme.auth

import jakarta.servlet.http.Cookie
import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RestController

@RestController
class CookieIssuerSafeController {
    @PostMapping("/login/cookie")
    fun setAuthCookie(resp: HttpServletResponse, sessionVal: String) {
        val cookie = Cookie("AUTH_SESSION", sessionVal).apply {
            isHttpOnly = true
            secure = true
            path = "/"
        }
        resp.addCookie(cookie)
    }
}
""",
    ),
    (
        "spring_ldap_injection",
        "CWE-90",
        "ldapi",
        "Spring LDAP filter concatenation injection",
        """\
package com.acme.directory

import javax.naming.directory.DirContext
import javax.naming.directory.SearchControls

class EmployeeDirectoryLookup(private val ctx: DirContext) {
    fun findEmployee(uid: String): List<String> {
        val filter = "(&(objectClass=person)(uid=$uid))"
        val results = ctx.search("ou=staff,dc=acme,dc=com", filter, SearchControls())
        val names = mutableListOf<String>()
        while (results.hasMore()) {
            names.add(results.next().name)
        }
        return names
    }
}
""",
        """\
package com.acme.directory

import javax.naming.directory.DirContext
import javax.naming.directory.SearchControls

class EmployeeDirectorySafeLookup(private val ctx: DirContext) {
    private val uidPattern = Regex("^[a-zA-Z0-9._-]{1,40}$")

    fun findEmployee(uid: String): List<String> {
        require(uidPattern.matches(uid)) { "Invalid LDAP uid" }
        val results = ctx.search(
            "ou=staff,dc=acme,dc=com",
            "(&(objectClass=person)(uid={0}))",
            arrayOf<Any>(uid),
            SearchControls()
        )
        val names = mutableListOf<String>()
        while (results.hasMore()) {
            names.add(results.next().name)
        }
        return names
    }
}
""",
    ),
    (
        "jvm_xpath_injection",
        "CWE-643",
        "xpathi",
        "XPath expression string interpolation injection",
        """\
package com.acme.catalog

import org.w3c.dom.Document
import javax.xml.xpath.XPathFactory

class XmlUserQuery {
    fun lookupRole(doc: Document, username: String, password: String): String {
        val xpath = XPathFactory.newInstance().newXPath()
        val expr = "/users/user[@name='$username' and @pass='$password']/role/text()"
        return xpath.evaluate(expr, doc)
    }
}
""",
        """\
package com.acme.catalog

import org.w3c.dom.Document
import javax.xml.namespace.QName
import javax.xml.xpath.XPathFactory
import javax.xml.xpath.XPathVariableResolver

class XmlUserSafeQuery {
    fun lookupRole(doc: Document, username: String): String {
        val xpath = XPathFactory.newInstance().newXPath()
        xpath.xPathVariableResolver = XPathVariableResolver { qname: QName ->
            if (qname.localPart == "u") username else null
        }
        return xpath.evaluate("/users/user[@name=\$u]/role/text()", doc)
    }
}
""",
    ),
    (
        "spring_header_crlf_injection",
        "CWE-113",
        "header",
        "HTTP response header CRLF injection",
        """\
package com.acme.download

import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class ExportHeaderController {
    @GetMapping("/export/csv")
    fun download(@RequestParam lang: String, resp: HttpServletResponse): String {
        resp.setHeader("Content-Language", lang)
        resp.setHeader("X-Report-Tag", "export-$lang")
        return "id,amount\\n1,42\\n"
    }
}
""",
        """\
package com.acme.download

import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class ExportHeaderSafeController {
    private val validLangs = setOf("en-US", "fr-FR", "de-DE", "es-ES")

    @GetMapping("/export/csv")
    fun download(@RequestParam lang: String, resp: HttpServletResponse): String {
        val safeLang = if (lang in validLangs) lang else "en-US"
        resp.setHeader("Content-Language", safeLang)
        resp.setHeader("X-Report-Tag", "export-$safeLang")
        return "id,amount\\n1,42\\n"
    }
}
""",
    ),
    (
        "spring_log_forging",
        "CWE-117",
        "loginjection",
        "SLF4J log injection with unsanitized newlines",
        """\
package com.acme.audit

import org.slf4j.LoggerFactory
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class AuthAuditController {
    private val log = LoggerFactory.getLogger(AuthAuditController::class.java)

    @PostMapping("/audit/note")
    fun addNote(@RequestParam userNote: String) {
        log.info("User submitted audit note: " + userNote)
    }
}
""",
        """\
package com.acme.audit

import org.slf4j.LoggerFactory
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class AuthAuditSafeController {
    private val log = LoggerFactory.getLogger(AuthAuditSafeController::class.java)

    @PostMapping("/audit/note")
    fun addNote(@RequestParam userNote: String) {
        val sanitized = userNote.replace(Regex("[\\r\\n\\t]"), " ").take(200)
        log.info("User submitted audit note: {}", sanitized)
    }
}
""",
    ),
    (
        "spring_csrf_disabled",
        "CWE-352",
        "csrf",
        "Spring Security CSRF protection explicitly disabled for browser app",
        """\
package com.acme.security

import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Configuration
import org.springframework.security.config.annotation.web.builders.HttpSecurity
import org.springframework.security.web.SecurityFilterChain

@Configuration
class InsecureWebSecurityConfig {
    @Bean
    fun filterChain(http: HttpSecurity): SecurityFilterChain {
        http.csrf { it.disable() }
            .authorizeHttpRequests { it.anyRequest().authenticated() }
        return http.build()
    }
}
""",
        """\
package com.acme.security

import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Configuration
import org.springframework.security.config.annotation.web.builders.HttpSecurity
import org.springframework.security.web.SecurityFilterChain
import org.springframework.security.web.csrf.CookieCsrfTokenRepository

@Configuration
class SecureWebSecurityConfig {
    @Bean
    fun filterChain(http: HttpSecurity): SecurityFilterChain {
        http.csrf { it.csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse()) }
            .authorizeHttpRequests { it.anyRequest().authenticated() }
        return http.build()
    }
}
""",
    ),
    (
        "jwt_none_algorithm_auth",
        "CWE-347",
        "crypto",
        "JWT decoded without cryptographic signature verification",
        """\
package com.acme.auth

import com.auth0.jwt.JWT

class TokenClaimsExtractor {
    fun extractSubject(bearerToken: String): String {
        val decoded = JWT.decode(bearerToken)
        return decoded.subject
    }
}
""",
        """\
package com.acme.auth

import com.auth0.jwt.JWT
import com.auth0.jwt.algorithms.Algorithm

class VerifiedTokenClaimsExtractor(signingSecret: String) {
    private val verifier = JWT.require(Algorithm.HMAC256(signingSecret))
        .withIssuer("acme-auth")
        .build()

    fun extractSubject(bearerToken: String): String {
        val verified = verifier.verify(bearerToken)
        return verified.subject
    }
}
""",
    ),
    (
        "android_pending_intent_mutable",
        "CWE-927",
        "misconfig",
        "Android implicit PendingIntent created with FLAG_MUTABLE",
        """\
package com.acme.notify

import android.app.PendingIntent
import android.content.Context
import android.content.Intent

class NotificationIntentBuilder {
    fun buildReplyIntent(context: Context): PendingIntent {
        val implicitIntent = Intent("com.acme.ACTION_QUICK_REPLY")
        return PendingIntent.getBroadcast(context, 0, implicitIntent, PendingIntent.FLAG_MUTABLE)
    }
}
""",
        """\
package com.acme.notify

import android.app.PendingIntent
import android.content.Context
import android.content.Intent

class NotificationIntentSafeBuilder {
    fun buildReplyIntent(context: Context, receiverClass: Class<*>) : PendingIntent {
        val explicitIntent = Intent(context, receiverClass)
        return PendingIntent.getBroadcast(context, 0, explicitIntent, PendingIntent.FLAG_IMMUTABLE)
    }
}
""",
    ),
    (
        "android_external_storage_secret",
        "CWE-312",
        "crypto",
        "Writing sensitive OAuth refresh token to world-accessible external storage",
        """\
package com.acme.mobile

import android.os.Environment
import java.io.File

class OfflineTokenCache {
    fun persistRefreshToken(refreshToken: String) {
        val publicDir = Environment.getExternalStorageDirectory()
        File(publicDir, "acme_refresh_token.txt").writeText(refreshToken)
    }
}
""",
        """\
package com.acme.mobile

import android.content.Context
import androidx.security.crypto.EncryptedFile
import androidx.security.crypto.MasterKey
import java.io.File

class OfflineTokenSafeCache(private val context: Context) {
    fun persistRefreshToken(refreshToken: String) {
        val masterKey = MasterKey.Builder(context)
            .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
            .build()
        val target = File(context.filesDir, "acme_refresh_token.enc")
        val encFile = EncryptedFile.Builder(
            context, target, masterKey, EncryptedFile.FileEncryptionScheme.AES256_GCM_HKDF_4KB
        ).build()
        encFile.openFileOutput().use { it.write(refreshToken.toByteArray()) }
    }
}
""",
    ),
    (
        "jvm_temp_file_predictable",
        "CWE-377",
        "misconfig",
        "Insecure predictable world-readable temp file creation in /tmp",
        """\
package com.acme.io

import java.io.File

class ScratchExportWriter {
    fun writeExport(secretCsv: String): File {
        val f = File("/tmp/acme_export.csv")
        f.writeText(secretCsv)
        return f
    }
}
""",
        """\
package com.acme.io

import java.nio.file.Files
import java.nio.file.Path
import java.nio.file.attribute.PosixFilePermissions

class ScratchExportSafeWriter {
    fun writeExport(secretCsv: String): Path {
        val attrs = PosixFilePermissions.asFileAttribute(PosixFilePermissions.fromString("rw-------"))
        val p = Files.createTempFile("acme_export_", ".csv", attrs)
        Files.writeString(p, secretCsv)
        return p
    }
}
""",
    ),
    (
        "spring_ssti_freemarker",
        "CWE-1336",
        "ssti",
        "FreeMarker server-side template injection from raw request string",
        """\
package com.acme.mail

import freemarker.template.Configuration
import freemarker.template.Template
import java.io.StringReader
import java.io.StringWriter

class GreetingTemplateRenderer(private val cfg: Configuration) {
    fun renderCustom(userTemplate: String, model: Map<String, Any>): String {
        val tpl = Template("inline", StringReader(userTemplate), cfg)
        val out = StringWriter()
        tpl.process(model, out)
        return out.toString()
    }
}
""",
        """\
package com.acme.mail

import freemarker.template.Configuration
import java.io.StringWriter

class GreetingTemplateSafeRenderer(private val cfg: Configuration) {
    fun renderWelcome(userName: String): String {
        val tpl = cfg.getTemplate("welcome.ftl")
        val out = StringWriter()
        tpl.process(mapOf("userName" to userName), out)
        return out.toString()
    }
}
""",
    ),
    (
        "spring_spel_codei",
        "CWE-94",
        "codei",
        "Spring SpEL ExpressionParser evaluating untrusted input",
        """\
package com.acme.pricing

import org.springframework.expression.spel.standard.SpelExpressionParser
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class FormulaController {
    private val parser = SpelExpressionParser()

    @GetMapping("/pricing/eval")
    fun compute(@RequestParam expr: String): String {
        val result = parser.parseExpression(expr).value
        return result?.toString() ?: ""
    }
}
""",
        """\
package com.acme.pricing

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class FormulaSafeController {
    @GetMapping("/pricing/eval")
    fun compute(@RequestParam op: String, @RequestParam a: Double, @RequestParam b: Double): Double {
        return when (op) {
            "add" -> a + b
            "mul" -> a * b
            "sub" -> a - b
            else -> throw IllegalArgumentException("Unsupported operation")
        }
    }
}
""",
    ),
    (
        "ktor_tls_cleartext_http",
        "CWE-319",
        "crypto",
        "Sending bearer credentials over cleartext HTTP endpoint",
        """\
package com.acme.sync

import io.ktor.client.*
import io.ktor.client.request.*

class TelemetryUploader(private val client: HttpClient) {
    suspend fun pushCredentials(apiToken: String, payload: String) {
        client.post("http://telemetry.internal.example.com/v1/events") {
            header("Authorization", "Bearer $apiToken")
            setBody(payload)
        }
    }
}
""",
        """\
package com.acme.sync

import io.ktor.client.*
import io.ktor.client.request.*

class TelemetrySafeUploader(private val client: HttpClient) {
    suspend fun pushCredentials(apiToken: String, payload: String) {
        client.post("https://telemetry.internal.example.com/v1/events") {
            header("Authorization", "Bearer $apiToken")
            setBody(payload)
        }
    }
}
""",
    ),
    (
        "spring_mass_assignment_auth",
        "CWE-915",
        "proto",
        "Spring controller binding raw entity directly with isAdmin field",
        """\
package com.acme.users

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class UserAccount(val id: Long, var email: String, var isAdmin: Boolean)

interface UserRepo { fun save(u: UserAccount): UserAccount }

@RestController
class ProfileUpdateController(private val repo: UserRepo) {
    @PostMapping("/profile/update")
    fun updateProfile(@RequestBody account: UserAccount): UserAccount {
        return repo.save(account)
    }
}
""",
        """\
package com.acme.users

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class ProfilePatchDto(val email: String)
data class ManagedAccount(val id: Long, var email: String, val isAdmin: Boolean)

interface ManagedUserRepo {
    fun findById(id: Long): ManagedAccount
    fun save(u: ManagedAccount): ManagedAccount
}

@RestController
class ProfileUpdateSafeController(private val repo: ManagedUserRepo) {
    @PostMapping("/profile/update")
    fun updateProfile(currentUserId: Long, @RequestBody patch: ProfilePatchDto): ManagedAccount {
        val existing = repo.findById(currentUserId)
        existing.email = patch.email
        return repo.save(existing)
    }
}
""",
    ),
    (
        "ktor_timing_unsafe_secret_compare",
        "CWE-208",
        "crypto",
        "Non-constant-time webhook HMAC signature string equality check",
        """\
package com.acme.webhooks

class SignatureVerifier {
    fun verifyHmac(expectedHex: String, providedHex: String): Boolean {
        return expectedHex == providedHex
    }
}
""",
        """\
package com.acme.webhooks

import java.security.MessageDigest

class SignatureSafeVerifier {
    fun verifyHmac(expectedHex: String, providedHex: String): Boolean {
        return MessageDigest.isEqual(
            expectedHex.toByteArray(Charsets.UTF_8),
            providedHex.toByteArray(Charsets.UTF_8)
        )
    }
}
""",
    ),
    (
        "spring_stacktrace_infoleak",
        "CWE-209",
        "infoleak",
        "Returning raw exception stack trace to HTTP clients",
        """\
package com.acme.api

import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.ExceptionHandler
import org.springframework.web.bind.annotation.RestControllerAdvice
import java.io.PrintWriter
import java.io.StringWriter

@RestControllerAdvice
class VerboseErrorAdvice {
    @ExceptionHandler(Exception::class)
    fun handleAny(ex: Exception): ResponseEntity<String> {
        val sw = StringWriter()
        ex.printStackTrace(PrintWriter(sw))
        return ResponseEntity.internalServerError().body(sw.toString())
    }
}
""",
        """\
package com.acme.api

import org.slf4j.LoggerFactory
import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.ExceptionHandler
import org.springframework.web.bind.annotation.RestControllerAdvice

@RestControllerAdvice
class SafeErrorAdvice {
    private val log = LoggerFactory.getLogger(SafeErrorAdvice::class.java)

    @ExceptionHandler(Exception::class)
    fun handleAny(ex: Exception): ResponseEntity<Map<String, String>> {
        log.error("Unhandled request failure", ex)
        return ResponseEntity.internalServerError().body(mapOf("error" to "Internal server error"))
    }
}
""",
    ),
    (
        "android_exported_broadcast_auth",
        "CWE-926",
        "misconfig",
        "Android dynamic receiver registered with RECEIVER_EXPORTED for sensitive command",
        """\
package com.acme.mobile

import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter

class SyncReceiverRegistrar {
    fun register(context: Context, receiver: BroadcastReceiver) {
        val filter = IntentFilter("com.acme.INTERNAL_WIPE_CACHE")
        context.registerReceiver(receiver, filter, Context.RECEIVER_EXPORTED)
    }
}
""",
        """\
package com.acme.mobile

import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter

class SyncReceiverSafeRegistrar {
    fun register(context: Context, receiver: BroadcastReceiver) {
        val filter = IntentFilter("com.acme.INTERNAL_WIPE_CACHE")
        context.registerReceiver(receiver, filter, Context.RECEIVER_NOT_EXPORTED)
    }
}
""",
    ),
    (
        "ktor_idor_missing_authz",
        "CWE-639",
        "auth",
        "Ktor invoice fetch directly by path ID without tenant ownership check",
        """\
package com.acme.billing

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

interface InvoiceStore {
    fun loadById(id: Long): Pair<Long, String>?
}

fun Route.invoiceFetchRoute(store: InvoiceStore) {
    get("/invoices/{id}") {
        val invoiceId = call.parameters["id"]?.toLong() ?: 0L
        val record = store.loadById(invoiceId)
        call.respondText(record?.second ?: "not found")
    }
}
""",
        """\
package com.acme.billing

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

interface ScopedInvoiceStore {
    fun loadForTenant(id: Long, tenantId: Long): String?
}

fun Route.invoiceFetchSafeRoute(store: ScopedInvoiceStore, currentTenant: (ApplicationCall) -> Long?) {
    get("/invoices/{id}") {
        val tenantId = currentTenant(call) ?: return@get call.respond(HttpStatusCode.Unauthorized)
        val invoiceId = call.parameters["id"]?.toLongOrNull() ?: return@get call.respond(HttpStatusCode.BadRequest)
        val payload = store.loadForTenant(invoiceId, tenantId)
            ?: return@get call.respond(HttpStatusCode.Forbidden)
        call.respondText(payload)
    }
}
""",
    ),
    (
        "jvm_reflection_classload_codei",
        "CWE-470",
        "codei",
        "Unsafe reflective Class.forName instantiation from request input",
        """\
package com.acme.plugins

class DynamicHandlerLoader {
    fun instantiate(className: String): Any {
        val clazz = Class.forName(className)
        return clazz.getDeclaredConstructor().newInstance()
    }
}
""",
        """\
package com.acme.plugins

class SafeHandlerRegistry(private val handlers: Map<String, () -> Any>) {
    fun instantiate(handlerKey: String): Any {
        val factory = handlers[handlerKey] ?: throw IllegalArgumentException("Unknown handler")
        return factory()
    }
}
""",
    ),
]


def main() -> None:
    assert len(PAIRS) >= 50 and len({p[0] for p in PAIRS}) == len(PAIRS), f"Duplicate or too few pairs: {len(PAIRS)}"
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)

    cases: list[dict[str, Any]] = []
    for idx, (slug, cwe, fam, desc, tp_code, tn_code) in enumerate(PAIRS, start=1):
        for tag, is_vuln, code in (("tp", True, tp_code), ("fp", False, tn_code)):
            fname = f"kt_{idx:02d}_{slug}_{tag}.kt"
            fpath = OUT / fname
            fpath.write_text(code, encoding="utf-8")
            rel = fpath.relative_to(ROOT).as_posix()
            cases.append({
                "id": f"ironoak_kotlin/{fpath.stem}",
                "language": "kotlin",
                "tier": "ironoak_kotlin",
                "expected_vulnerable": is_vuln,
                "cwe": cwe,
                "cwe_family": fam,
                "target_file": rel,
                "files": [rel],
                "description": f"Kotlin ({tag}): {desc}",
            })

    manifest = {
        "schema_version": 1,
        "corpus": "ironoak_kotlin",
        "license": "MIT",
        "total_cases": len(cases),
        "cases": cases,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"[ok] ironoak_kotlin: {len(cases)} cases ({len(PAIRS)} TP / {len(PAIRS)} TN)")


if __name__ == "__main__":
    main()
