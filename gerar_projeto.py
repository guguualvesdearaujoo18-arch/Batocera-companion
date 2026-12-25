from pathlib import Path

def write(path, content):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.lstrip('\n'), encoding='utf-8')

GRADLE_PROPERTIES = r'''
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.enableJetifier=false
kotlin.code.style=official
'''

SETTINGS_GRADLE = r'''
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "BatoceraCompanion"
include(":app")
'''

ROOT_BUILD_GRADLE = r'''
plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.0.21" apply false
}
'''

APP_BUILD_GRADLE = r'''
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}
android {
    namespace = "com.batocera.companion"
    compileSdk = 35
    defaultConfig {
        applicationId = "com.batocera.companion"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
    packaging {
        resources {
            excludes += setOf(
                "META-INF/versions/*/OSGI-INF/MANIFEST.MF",
                "META-INF/versions/**/OSGI-INF/MANIFEST.MF",
                "META-INF/DEPENDENCIES",
                "META-INF/LICENSE*",
                "META-INF/NOTICE*",
                "META-INF/INDEX.LIST",
                "META-INF/*.kotlin_module"
            )
        }
    }
}
dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.activity:activity-compose:1.9.3")
    implementation(platform("androidx.compose:compose-bom:2024.12.01"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-extended")
    implementation("io.coil-kt:coil-compose:2.7.0")
    implementation("com.squareup.okhttp3:okhttp:4.12.0")
    implementation("eu.agno3.jcifs:jcifs-ng:2.1.10")
    implementation("com.github.mwiede:jsch:0.2.17")
    implementation("org.slf4j:slf4j-nop:2.0.12")
}
'''

MANIFEST_XML = r'''
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="Batocera Companion"
        android:theme="@android:style/Theme.Material.NoActionBar"
        android:usesCleartextTraffic="true">
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
'''

ICON_BG_XML = r'''
<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:fillColor="#0B0E14" android:pathData="M0,0h108v108h-108z"/>
    <path android:fillColor="#151A23" android:pathData="M0,66L108,26L108,108L0,108Z"/>
    <path android:strokeColor="#00A8FF" android:strokeAlpha="0.35" android:strokeWidth="1.5"
        android:pathData="M54,16a38,38 0 1,0 0,76a38,38 0 1,0 0,-76"/>
</vector>
'''

ICON_FG_XML = r'''
<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:strokeColor="#FFFFFF" android:strokeWidth="2.4" android:strokeLineCap="round"
        android:pathData="M31,39h10M67,39h10"/>
    <path android:fillColor="#00A8FF" android:strokeColor="#FFFFFF" android:strokeWidth="1.6"
        android:pathData="M37,40C31,40 27,45 25,54L23,66C22,71 26,74 30,71L37,64C39,62 41,61 44,61H64C67,61 69,62 71,64L78,71C82,74 86,71 85,66L83,54C81,45 77,40 71,40Z"/>
    <path android:fillColor="#FFFFFF"
        android:pathData="M34.5,45.5h3v4h4v3h-4v4h-3v-4h-4v-3h4z"/>
    <path android:fillColor="#0B0E14" android:pathData="M50,48h8v3h-8z"/>
    <path android:fillColor="#FFFFFF"
        android:pathData="M72,44.5a2,2 0 1,0 0,4a2,2 0 1,0 0,-4M72,53.5a2,2 0 1,0 0,4a2,2 0 1,0 0,-4M67.5,49a2,2 0 1,0 0,4a2,2 0 1,0 0,-4M76.5,49a2,2 0 1,0 0,4a2,2 0 1,0 0,-4"/>
    <path android:fillColor="#0B0E14" android:strokeColor="#FFFFFF" android:strokeWidth="1.2"
        android:pathData="M44,53.5a3.5,3.5 0 1,0 0,7a3.5,3.5 0 1,0 0,-7M64,53.5a3.5,3.5 0 1,0 0,7a3.5,3.5 0 1,0 0,-7"/>
</vector>
'''

ICON_ADAPTIVE_XML = r'''
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background"/>
    <foreground android:drawable="@drawable/ic_launcher_foreground"/>
</adaptive-icon>
'''

MAIN_KT = r'''
package com.batocera.companion

import android.content.Context
import android.net.Uri
import android.os.Bundle
import android.provider.OpenableColumns
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.text.input.VisualTransformation
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.AsyncImage
import com.jcraft.jsch.ChannelExec
import com.jcraft.jsch.JSch
import jcifs.config.PropertyConfiguration
import jcifs.context.BaseContext
import jcifs.smb.NtlmPasswordAuthenticator
import jcifs.smb.SmbFile
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONArray
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.util.Properties
import java.util.concurrent.TimeUnit

val BgDark = Color(0xFF0B0E14)
val CardDark = Color(0xFF151A23)
val BorderDark = Color(0xFF232C3D)
val NeonBlue = Color(0xFF00A8FF)
val TextMain = Color(0xFFF0F4F8)
val TextDim = Color(0xFF8B99AD)
val OkGreen = Color(0xFF00E676)
val DangerRed = Color(0xFFFF4D6D)

data class BatoceraCfg(val ip: String, val user: String, val pass: String, val smbShare: String)
data class SystemInfo(val name: String, val fullname: String, val totalGames: Int)
data class GameInfo(
    val id: String, val name: String, val path: String, val systemName: String,
    val desc: String, val developer: String, val genre: String,
    val releaseDate: String, val rating: String, val coverUrl: String
)
data class SysStats(val temp: String = "--", val ram: String = "--", val disk: String = "--", val uptime: String = "--")

private val httpClient = OkHttpClient.Builder()
    .connectTimeout(4, TimeUnit.SECONDS)
    .readTimeout(12, TimeUnit.SECONDS)
    .build()

private fun loadCfg(ctx: Context): BatoceraCfg {
    val p = ctx.getSharedPreferences("batocera_prefs", Context.MODE_PRIVATE)
    return BatoceraCfg(
        p.getString("ip", "192.168.1.100") ?: "192.168.1.100",
        p.getString("user", "root") ?: "root",
        p.getString("pass", "linux") ?: "linux",
        p.getString("smb_share", "share") ?: "share"
    )
}

private fun saveCfg(ctx: Context, c: BatoceraCfg) {
    ctx.getSharedPreferences("batocera_prefs", Context.MODE_PRIVATE).edit()
        .putString("ip", c.ip.trim())
        .putString("user", c.user.trim())
        .putString("pass", c.pass)
        .putString("smb_share", c.smbShare.trim().ifBlank { "share" })
        .apply()
}

private suspend fun httpGet(url: String): Result<Pair<Int, String>> = withContext(Dispatchers.IO) {
    runCatching {
        httpClient.newCall(Request.Builder().url(url).build()).execute().use { r ->
            r.code to (r.body?.string() ?: "")
        }
    }
}

private suspend fun httpPost(url: String, body: String): Result<Pair<Int, String>> = withContext(Dispatchers.IO) {
    runCatching {
        val reqBody = body.toRequestBody("text/plain; charset=utf-8".toMediaType())
        httpClient.newCall(Request.Builder().url(url).post(reqBody).build()).execute().use { r ->
            r.code to (r.body?.string() ?: "")
        }
    }
}

private fun parseGame(o: JSONObject, ip: String, fbSys: String = ""): GameInfo {
    val sys = o.optString("systemName", fbSys).ifBlank { fbSys }
    val id = o.optString("id", "")
    var cover = ""
    for (k in listOf("thumbnail", "boxart", "image", "marquee")) {
        val v = o.optString(k, "")
        if (v.isNotBlank()) {
            cover = when {
                v.startsWith("http") -> v
                v.startsWith("/") -> "http://$ip:1234$v"
                sys.isNotBlank() && id.isNotBlank() -> "http://$ip:1234/systems/$sys/games/$id/media/$k"
                else -> ""
            }
            if (cover.isNotBlank()) break
        }
    }
    val rd = o.optString("releaseDate", o.optString("releasedate", ""))
    val date = if (rd.length >= 8 && rd.take(8).all { it.isDigit() }) "${rd.substring(0, 4)}-${rd.substring(4, 6)}-${rd.substring(6, 8)}" else rd
    val rt = o.optString("rating", "").toFloatOrNull()
    val rating = if (rt != null && rt > 0f) "${(rt * 100).toInt()}%" else ""
    val path = o.optString("path", "")
    return GameInfo(id, o.optString("name", path.substringAfterLast("/").ifBlank { "Jogo" }), path, sys,
        o.optString("desc", ""), o.optString("developer", ""), o.optString("genre", ""), date, rating, cover)
}

private suspend fun fetchRunning(ip: String): Pair<Boolean, GameInfo?> {
    val res = httpGet("http://$ip:1234/runningGame")
    if (res.isFailure) return false to null
    val (code, body) = res.getOrThrow()
    val t = body.trim()
    val game = if (code == 200 && t.startsWith("{")) runCatching { parseGame(JSONObject(t), ip) }.getOrNull() else null
    return true to game
}

private suspend fun fetchSystems(ip: String): List<SystemInfo> {
    val body = httpGet("http://$ip:1234/systems").getOrNull()?.second?.trim() ?: return emptyList()
    if (!body.startsWith("[")) return emptyList()
    return runCatching {
        val arr = JSONArray(body)
        (0 until arr.length()).mapNotNull { i ->
            val o = arr.getJSONObject(i)
            val name = o.optString("name", "")
            if (name.isBlank()) null else SystemInfo(name, o.optString("fullname", name).ifBlank { name }, o.optInt("totalGames", 0))
        }
    }.getOrDefault(emptyList())
}

private suspend fun fetchGames(ip: String, sys: String): List<GameInfo> {
    val body = httpGet("http://$ip:1234/systems/$sys/games").getOrNull()?.second?.trim() ?: return emptyList()
    if (!body.startsWith("[")) return emptyList()
    return runCatching {
        val arr = JSONArray(body)
        (0 until arr.length()).map { parseGame(arr.getJSONObject(it), ip, sys) }.sortedBy { it.name.lowercase() }
    }.getOrDefault(emptyList())
}

private suspend fun runSsh(cfg: BatoceraCfg, cmd: String): Result<String> = withContext(Dispatchers.IO) {
    runCatching {
        val session = JSch().getSession(cfg.user, cfg.ip, 22).apply {
            setPassword(cfg.pass)
            setConfig("StrictHostKeyChecking", "no")
            connect(4000)
        }
        try {
            val ch = session.openChannel("exec") as ChannelExec
            ch.setCommand(cmd)
            ch.setInputStream(null)
            val errBuf = ByteArrayOutputStream()
            ch.setErrStream(errBuf)
            val out = ch.getInputStream()
            ch.connect(4000)
            val stdout = out.bufferedReader().readText()
            val stderr = errBuf.toString("UTF-8")
            ch.disconnect()
            (stdout + if (stderr.isNotBlank()) "\n$stderr" else "").trim().ifBlank { "(Sem saída)" }
        } finally { session.disconnect() }
    }
}

private suspend fun fetchStats(cfg: BatoceraCfg): SysStats {
    val cmd = "T=\$(cat /sys/class/thermal/thermal_zone*/temp /sys/class/hwmon/hwmon*/temp*_input 2>/dev/null | awk '\$1>1000{print \$1}' | sort -nr | head -n1); " +
        "if [ -n \"\$T\" ]; then awk -v t=\"\$T\" 'BEGIN{printf \"%.1f°C\", t/1000}'; else echo \"N/A\"; fi; echo -n \"|\"; " +
        "awk '/MemTotal/{t=\$2}/MemAvailable/{a=\$2}/MemFree/{if(!a)a=\$2}END{u=t-a;if(t>0)printf \"%d/%d MB (%d%%)\",u/1024,t/1024,(u*100)/t;else print \"N/A\"}' /proc/meminfo; echo -n \"|\"; " +
        "df -Pk /userdata 2>/dev/null | awk 'NR==2{printf \"%.1f GB (%s)\",\$4/1048576,\$5}'; echo -n \"|\"; " +
        "awk '{s=int(\$1);d=int(s/86400);h=int((s%86400)/3600);m=int((s%3600)/60);if(d>0)printf \"%dd %dh %dm\",d,h,m;else printf \"%dh %dm\",h,m}' /proc/uptime"
    val raw = runSsh(cfg, cmd).getOrNull() ?: return SysStats()
    val p = raw.split("|")
    return if (p.size >= 4) SysStats(p[0].trim(), p[1].trim(), p[2].trim(), p[3].trim()) else SysStats()
}

private fun fileMeta(ctx: Context, uri: Uri): Pair<String, Long> {
    var name = "rom_${System.currentTimeMillis()}.bin"
    var size = 0L
    ctx.contentResolver.query(uri, null, null, null, null)?.use { c ->
        val nIdx = c.getColumnIndex(OpenableColumns.DISPLAY_NAME)
        val sIdx = c.getColumnIndex(OpenableColumns.SIZE)
        if (c.moveToFirst()) {
            if (nIdx >= 0) c.getString(nIdx)?.let { if (it.isNotBlank()) name = it }
            if (sIdx >= 0) size = c.getLong(sIdx)
        }
    }
    return name to size
}

private suspend fun uploadSmb(
    ctx: Context, cfg: BatoceraCfg, sys: String, uris: List<Uri>, onProg: (Float, String) -> Unit
): Result<Int> = withContext(Dispatchers.IO) {
    runCatching {
        val props = Properties().apply {
            setProperty("jcifs.smb.client.minVersion", "SMB202")
            setProperty("jcifs.smb.client.maxVersion", "SMB311")
            setProperty("jcifs.smb.client.dfs.disabled", "true")
        }
        val base = BaseContext(PropertyConfiguration(props))
        val auth = if (cfg.user.isNotBlank()) base.withCredentials(NtlmPasswordAuthenticator("", cfg.user, cfg.pass)) else base.withAnonymousCredentials()
        val dirUrl = "smb://${cfg.ip}/${cfg.smbShare.trim('/').ifBlank { "share" }}/roms/${sys.trim('/')}/"
        val dir = SmbFile(dirUrl, auth)
        try { if (!dir.exists()) dir.mkdirs() } finally { dir.close() }
        val metas = uris.map { it to fileMeta(ctx, it) }
        val total = metas.sumOf { it.second.second }.coerceAtLeast(0L)
        var sent = 0L
        val buf = ByteArray(65536)
        metas.forEachIndexed { idx, (uri, meta) ->
            val name = meta.first
            withContext(Dispatchers.Main) { onProg(if (total > 0) sent.toFloat() / total else idx.toFloat() / metas.size, "(${idx + 1}/${metas.size}) $name") }
            val remote = SmbFile(dirUrl + name, auth)
            try {
                ctx.contentResolver.openInputStream(uri)?.use { inp ->
                    remote.openOutputStream(false).use { out ->
                        var last = 0L
                        while (true) {
                            val n = inp.read(buf)
                            if (n <= 0) break
                            out.write(buf, 0, n)
                            sent += n
                            val now = System.currentTimeMillis()
                            if (now - last > 120 && total > 0) {
                                last = now
                                val p = (sent.toFloat() / total).coerceIn(0f, 1f)
                                withContext(Dispatchers.Main) { onProg(p, "(${idx + 1}/${metas.size}) $name") }
                            }
                        }
                    }
                } ?: error("Erro ao ler $name")
            } finally { remote.close() }
        }
        withContext(Dispatchers.Main) { onProg(1f, "Concluído (${metas.size} arquivo(s))") }
        metas.size
    }
}

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = 0xFF0B0E14.toInt()
        window.navigationBarColor = 0xFF151A23.toInt()
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(primary = NeonBlue, background = BgDark, surface = CardDark, onBackground = TextMain, onSurface = TextMain)) {
                BatoceraCompanionApp()
            }
        }
    }
}

@Composable
fun BatoceraCompanionApp() {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val snack = remember { SnackbarHostState() }
    var cfg by remember { mutableStateOf(loadCfg(ctx)) }
    var tab by remember { mutableIntStateOf(0) }
    var online by remember { mutableStateOf(false) }
    var running by remember { mutableStateOf<GameInfo?>(null) }
    var stats by remember { mutableStateOf(SysStats()) }
    var systems by remember { mutableStateOf<List<SystemInfo>>(emptyList()) }
    var selSys by remember { mutableStateOf("") }
    var games by remember { mutableStateOf<List<GameInfo>>(emptyList()) }
    var loadingGames by remember { mutableStateOf(false) }
    var search by remember { mutableStateOf("") }
    var detail by remember { mutableStateOf<GameInfo?>(null) }
    var uploadSys by remember { mutableStateOf("snes") }
    var picked by remember { mutableStateOf<List<Uri>>(emptyList()) }
    var uploading by remember { mutableStateOf(false) }
    var uploadProg by remember { mutableFloatStateOf(0f) }
    var uploadStatus by remember { mutableStateOf("") }
    var sshCmd by remember { mutableStateOf("uname -a") }
    var sshOut by remember { mutableStateOf("Pronto para executar comandos SSH...") }
    var sshBusy by remember { mutableStateOf(false) }

    fun toast(msg: String) { scope.launch { snack.showSnackbar(msg) } }
    fun refreshDash() {
        scope.launch {
            val (ok, g) = fetchRunning(cfg.ip)
            online = ok; running = g
            val sysList = fetchSystems(cfg.ip)
            if (sysList.isNotEmpty()) {
                systems = sysList
                if (selSys.isBlank()) selSys = sysList.first().name
            }
            stats = fetchStats(cfg)
        }
    }

    LaunchedEffect(cfg.ip, cfg.user, cfg.pass) { refreshDash() }
    LaunchedEffect(selSys, cfg.ip) {
        if (selSys.isNotBlank()) {
            loadingGames = true
            games = fetchGames(cfg.ip, selSys)
            loadingGames = false
        }
    }

    val navs = listOf("Painel" to Icons.Rounded.Dashboard, "Jogos" to Icons.Rounded.SportsEsports,
        "Enviar" to Icons.Rounded.UploadFile, "Scripts" to Icons.Rounded.Terminal, "Sistema" to Icons.Rounded.Settings)

    Scaffold(
        containerColor = BgDark,
        snackbarHost = { SnackbarHost(snack) },
        topBar = {
            Surface(color = CardDark, shadowElevation = 4.dp) {
                Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Rounded.SportsEsports, null, tint = NeonBlue, modifier = Modifier.size(26.dp))
                    Spacer(Modifier.width(10.dp))
                    Column(Modifier.weight(1f)) {
                        Text("Batocera Companion", color = TextMain, fontWeight = FontWeight.Bold, fontSize = 17.sp)
                        Text(cfg.ip, color = TextDim, fontSize = 12.sp)
                    }
                    Surface(color = (if (online) OkGreen else DangerRed).copy(alpha = 0.16f), shape = RoundedCornerShape(20.dp)) {
                        Text(if (online) "ONLINE" else "OFFLINE", color = if (online) OkGreen else DangerRed,
                            fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp))
                    }
                    IconButton(onClick = { refreshDash(); toast("Atualizando...") }) { Icon(Icons.Rounded.Refresh, null, tint = NeonBlue) }
                }
            }
        },
        bottomBar = {
            NavigationBar(containerColor = CardDark) {
                navs.forEachIndexed { idx, (label, icon) ->
                    NavigationBarItem(
                        selected = tab == idx, onClick = { tab = idx; if (idx != 1) detail = null },
                        icon = { Icon(icon, label) }, label = { Text(label, fontSize = 11.sp, maxLines = 1) },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = NeonBlue, selectedTextColor = NeonBlue,
                            indicatorColor = NeonBlue.copy(alpha = 0.16f), unselectedIconColor = TextDim, unselectedTextColor = TextDim)
                    )
                }
            }
        }
    ) { pad ->
        Box(Modifier.fillMaxSize().padding(pad).padding(14.dp)) {
            when (tab) {
                0 -> PainelTab(running, stats, onKill = {
                    scope.launch { httpGet("http://${cfg.ip}:1234/emukill"); toast("Emulador encerrado"); refreshDash() }
                }, onRefresh = { refreshDash() })
                1 -> JogosTab(systems, selSys, games, loadingGames, search, detail,
                    onSelSys = { selSys = it; detail = null }, onSearch = { search = it },
                    onPickGame = { detail = it }, onBack = { detail = null },
                    onLaunch = { g -> scope.launch { httpPost("http://${cfg.ip}:1234/launch", g.path); toast("Iniciando ${g.name}"); refreshDash() } })
                2 -> EnviarTab(cfg, systems, uploadSys, picked, uploading, uploadProg, uploadStatus,
                    onSysChange = { uploadSys = it }, onPicked = { picked = it },
                    onUpload = {
                        if (picked.isEmpty() || uploadSys.isBlank()) toast("Selecione sistema e arquivos")
                        else scope.launch {
                            uploading = true
                            val r = uploadSmb(ctx, cfg, uploadSys, picked) { p, s -> uploadProg = p; uploadStatus = s }
                            uploading = false
                            toast(r.fold({ "$it arquivo(s) enviado(s)!" }, { "Erro SMB: ${it.message}" }))
                        }
                    },
                    onReload = { scope.launch { httpGet("http://${cfg.ip}:1234/reloadgames"); toast("Lista de jogos atualizada!") } })
                3 -> ScriptsTab(sshCmd, sshOut, sshBusy, onCmdChange = { sshCmd = it }, onRun = { cmd ->
                    scope.launch {
                        sshBusy = true
                        sshOut = runSsh(cfg, cmd).fold({ it }, { "Erro SSH: ${it.message}" })
                        sshBusy = false
                    }
                })
                4 -> SistemaTab(cfg, onSave = { c -> saveCfg(ctx, c); cfg = c; toast("Configurações salvas") },
                    onKillEmu = { scope.launch { httpGet("http://${cfg.ip}:1234/emukill"); toast("Emulador encerrado") } },
                    onRestartEs = { scope.launch { httpGet("http://${cfg.ip}:1234/quit"); toast("Reiniciando EmulationStation") } },
                    onReboot = { scope.launch { runSsh(cfg, "reboot"); toast("Reiniciando PC...") } },
                    onPoweroff = { scope.launch { runSsh(cfg, "poweroff"); toast("Desligando Batocera...") } })
            }
        }
    }
}

@Composable
fun NeonCard(modifier: Modifier = Modifier, active: Boolean = false, content: @Composable ColumnScope.() -> Unit) {
    Card(
        modifier = modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(containerColor = CardDark),
        shape = RoundedCornerShape(14.dp),
        border = BorderStroke(1.dp, if (active) NeonBlue else BorderDark)
    ) { Column(Modifier.padding(14.dp), content = content) }
}

@Composable
fun PainelTab(running: GameInfo?, stats: SysStats, onKill: () -> Unit, onRefresh: () -> Unit) {
    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Text("JOGO ATIVO", color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        NeonCard(active = running != null) {
            if (running != null) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AsyncImage(model = running.coverUrl, contentDescription = running.name, contentScale = ContentScale.Crop,
                        modifier = Modifier.size(86.dp).clip(RoundedCornerShape(10.dp)).background(BgDark))
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(running.name, color = TextMain, fontWeight = FontWeight.Bold, fontSize = 17.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
                        Text(running.systemName.uppercase(), color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.SemiBold)
                        Spacer(Modifier.height(8.dp))
                        Button(onClick = onKill, colors = ButtonDefaults.buttonColors(containerColor = DangerRed), shape = RoundedCornerShape(10.dp)) {
                            Icon(Icons.Rounded.Close, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text("Encerrar (emukill)")
                        }
                    }
                }
            } else {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Rounded.SportsEsports, null, tint = TextDim, modifier = Modifier.size(40.dp))
                    Spacer(Modifier.width(12.dp))
                    Column {
                        Text("Nenhum jogo em execução", color = TextMain, fontWeight = FontWeight.SemiBold)
                        Text("EmulationStation em modo espera", color = TextDim, fontSize = 12.sp)
                    }
                }
            }
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
            Text("TELEMETRIA SSH", color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.Bold)
            TextButton(onClick = onRefresh) { Text("Atualizar", color = NeonBlue) }
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            StatTile(Modifier.weight(1f), Icons.Rounded.Thermostat, "CPU Temp", stats.temp)
            StatTile(Modifier.weight(1f), Icons.Rounded.Memory, "Memória RAM", stats.ram)
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            StatTile(Modifier.weight(1f), Icons.Rounded.Storage, "/userdata Livre", stats.disk)
            StatTile(Modifier.weight(1f), Icons.Rounded.Schedule, "Uptime", stats.uptime)
        }
    }
}

@Composable
fun StatTile(modifier: Modifier, icon: ImageVector, title: String, value: String) {
    NeonCard(modifier = modifier) {
        Icon(icon, null, tint = NeonBlue, modifier = Modifier.size(22.dp))
        Spacer(Modifier.height(6.dp))
        Text(title, color = TextDim, fontSize = 11.sp)
        Text(value, color = TextMain, fontWeight = FontWeight.Bold, fontSize = 14.sp, maxLines = 1, overflow = TextOverflow.Ellipsis)
    }
}

@Composable
fun JogosTab(
    systems: List<SystemInfo>, selSys: String, games: List<GameInfo>, loading: Boolean,
    search: String, detail: GameInfo?, onSelSys: (String) -> Unit, onSearch: (String) -> Unit,
    onPickGame: (GameInfo) -> Unit, onBack: () -> Unit, onLaunch: (GameInfo) -> Unit
) {
    if (detail != null) {
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            OutlinedButton(onClick = onBack, border = BorderStroke(1.dp, NeonBlue)) {
                Icon(Icons.Rounded.Close, null, tint = NeonBlue); Spacer(Modifier.width(6.dp)); Text("Voltar à lista", color = NeonBlue)
            }
            NeonCard(active = true) {
                if (detail.coverUrl.isNotBlank()) {
                    AsyncImage(model = detail.coverUrl, contentDescription = detail.name, contentScale = ContentScale.Fit,
                        modifier = Modifier.fillMaxWidth().height(220.dp).clip(RoundedCornerShape(10.dp)).background(BgDark))
                    Spacer(Modifier.height(12.dp))
                }
                Text(detail.name, color = TextMain, fontWeight = FontWeight.Bold, fontSize = 20.sp)
                Text("${detail.systemName.uppercase()} • ${detail.genre.ifBlank { "Retro" }}", color = NeonBlue, fontSize = 13.sp)
                if (detail.developer.isNotBlank() || detail.releaseDate.isNotBlank() || detail.rating.isNotBlank()) {
                    Spacer(Modifier.height(6.dp))
                    Text(listOf(detail.developer, detail.releaseDate, detail.rating).filter { it.isNotBlank() }.joinToString(" | "), color = TextDim, fontSize = 12.sp)
                }
                if (detail.desc.isNotBlank()) { Spacer(Modifier.height(10.dp)); Text(detail.desc, color = TextMain, fontSize = 13.sp) }
                Spacer(Modifier.height(14.dp))
                Button(onClick = { onLaunch(detail) }, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = NeonBlue), shape = RoundedCornerShape(10.dp)) {
                    Icon(Icons.Rounded.PlayArrow, null); Spacer(Modifier.width(6.dp)); Text("Iniciar Jogo", fontWeight = FontWeight.Bold)
                }
            }
        }
        return
    }
    Column(Modifier.fillMaxSize(), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            items(systems) { s ->
                FilterChip(
                    selected = s.name == selSys, onClick = { onSelSys(s.name) },
                    label = { Text("${s.fullname} (${s.totalGames})", fontSize = 12.sp) },
                    border = BorderStroke(1.dp, if (s.name == selSys) NeonBlue else BorderDark),
                    colors = FilterChipDefaults.filterChipColors(selectedContainerColor = NeonBlue.copy(alpha = 0.2f),
                        selectedLabelColor = NeonBlue, containerColor = CardDark, labelColor = TextDim)
                )
            }
        }
        OutlinedTextField(
            value = search, onValueChange = onSearch, singleLine = true, modifier = Modifier.fillMaxWidth(),
            placeholder = { Text("Buscar jogo por nome...", color = TextDim) },
            leadingIcon = { Icon(Icons.Rounded.Search, null, tint = NeonBlue) },
            colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = NeonBlue, unfocusedBorderColor = BorderDark,
                focusedTextColor = TextMain, unfocusedTextColor = TextMain, cursorColor = NeonBlue)
        )
        val filtered = remember(games, search) {
            if (search.isBlank()) games else games.filter { it.name.contains(search, ignoreCase = true) }
        }
        if (loading) Box(Modifier.fillMaxSize(), Alignment.Center) { CircularProgressIndicator(color = NeonBlue) }
        else LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(filtered) { g ->
                NeonCard(Modifier.clickable { onPickGame(g) }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        AsyncImage(model = g.coverUrl, contentDescription = g.name, contentScale = ContentScale.Crop,
                            modifier = Modifier.size(58.dp).clip(RoundedCornerShape(8.dp)).background(BgDark))
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Text(g.name, color = TextMain, fontWeight = FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis)
                            Text(g.genre.ifBlank { g.systemName.uppercase() }, color = TextDim, fontSize = 12.sp, maxLines = 1)
                        }
                        IconButton(onClick = { onLaunch(g) }) { Icon(Icons.Rounded.PlayArrow, null, tint = NeonBlue) }
                    }
                }
            }
        }
    }
}

@Composable
fun EnviarTab(
    cfg: BatoceraCfg, systems: List<SystemInfo>, sys: String, picked: List<Uri>,
    uploading: Boolean, prog: Float, status: String,
    onSysChange: (String) -> Unit, onPicked: (List<Uri>) -> Unit, onUpload: () -> Unit, onReload: () -> Unit
) {
    val ctx = LocalContext.current
    val picker = rememberLauncherForActivityResult(ActivityResultContracts.OpenMultipleDocuments()) { if (it.isNotEmpty()) onPicked(it) }
    val presets = remember(systems) { (systems.map { it.name } + listOf("snes", "nes", "gba", "psx", "ps2", "psp", "n64", "megadrive", "mame")).distinct() }
    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Text("ENVIO DE ROMS VIA SMBv2/SMBv3", color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            items(presets) { p ->
                FilterChip(selected = sys == p, onClick = { onSysChange(p) }, label = { Text(p, fontSize = 12.sp) },
                    border = BorderStroke(1.dp, if (sys == p) NeonBlue else BorderDark),
                    colors = FilterChipDefaults.filterChipColors(selectedContainerColor = NeonBlue.copy(alpha = 0.2f),
                        selectedLabelColor = NeonBlue, containerColor = CardDark, labelColor = TextDim))
            }
        }
        OutlinedTextField(
            value = sys, onValueChange = onSysChange, singleLine = true, label = { Text("Sistema de destino") },
            modifier = Modifier.fillMaxWidth(),
            colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = NeonBlue, unfocusedBorderColor = BorderDark,
                focusedTextColor = TextMain, unfocusedTextColor = TextMain, focusedLabelColor = NeonBlue, unfocusedLabelColor = TextDim)
        )
        NeonCard {
            Text("Destino: smb://${cfg.ip}/${cfg.smbShare}/roms/$sys/", color = NeonBlue, fontSize = 12.sp, fontFamily = FontFamily.Monospace)
            Spacer(Modifier.height(10.dp))
            OutlinedButton(onClick = { picker.launch(arrayOf("*/*")) }, enabled = !uploading, modifier = Modifier.fillMaxWidth(), border = BorderStroke(1.dp, NeonBlue)) {
                Icon(Icons.Rounded.FolderOpen, null, tint = NeonBlue); Spacer(Modifier.width(8.dp))
                Text("Selecionar Arquivos (${picked.size})", color = NeonBlue)
            }
            if (picked.isNotEmpty()) {
                Spacer(Modifier.height(8.dp))
                picked.take(6).forEach { Text("• ${fileMeta(ctx, it).first}", color = TextDim, fontSize = 12.sp, maxLines = 1, overflow = TextOverflow.Ellipsis) }
                if (picked.size > 6) Text("... e mais ${picked.size - 6}", color = TextDim, fontSize = 12.sp)
            }
            if (uploading || status.isNotBlank()) {
                Spacer(Modifier.height(12.dp))
                LinearProgressIndicator(progress = { prog }, modifier = Modifier.fillMaxWidth().height(8.dp).clip(RoundedCornerShape(4.dp)), color = NeonBlue, trackColor = BgDark)
                Spacer(Modifier.height(6.dp))
                Text("$status (${(prog * 100).toInt()}%)", color = TextMain, fontSize = 12.sp)
            }
            Spacer(Modifier.height(12.dp))
            Button(onClick = onUpload, enabled = !uploading, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = NeonBlue)) {
                Icon(Icons.Rounded.CloudUpload, null); Spacer(Modifier.width(8.dp)); Text(if (uploading) "Enviando..." else "Enviar Arquivos")
            }
        }
        OutlinedButton(onClick = onReload, modifier = Modifier.fillMaxWidth(), border = BorderStroke(1.dp, BorderDark)) {
            Icon(Icons.Rounded.Refresh, null, tint = TextMain); Spacer(Modifier.width(8.dp)); Text("Atualizar Lista (reloadgames)", color = TextMain)
        }
    }
}

@Composable
fun ScriptsTab(cmd: String, output: String, busy: Boolean, onCmdChange: (String) -> Unit, onRun: (String) -> Unit) {
    Column(Modifier.fillMaxSize(), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text("ATALHOS RÁPIDOS (SSH)", color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = { onRun("curl -s http://127.0.0.1:1234/reloadgames && echo 'Gamelists recarregadas'") }, enabled = !busy,
                modifier = Modifier.weight(1f), colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, NeonBlue)) {
                Text("reloadgames", color = NeonBlue, fontSize = 12.sp, maxLines = 1)
            }
            Button(onClick = { onRun("ntpd -qg 2>/dev/null || /etc/init.d/S49ntp restart; date") }, enabled = !busy,
                modifier = Modifier.weight(1f), colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, NeonBlue)) {
                Text("Sync NTP", color = NeonBlue, fontSize = 12.sp, maxLines = 1)
            }
            Button(onClick = { onRun("ls -lh /userdata/bios") }, enabled = !busy,
                modifier = Modifier.weight(1f), colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, NeonBlue)) {
                Text("Listar BIOS", color = NeonBlue, fontSize = 12.sp, maxLines = 1)
            }
        }
        OutlinedTextField(
            value = cmd, onValueChange = onCmdChange, singleLine = true, label = { Text("Comando SSH livre") }, modifier = Modifier.fillMaxWidth(),
            colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = NeonBlue, unfocusedBorderColor = BorderDark,
                nBlue, unfocusedLabelColor = TextDim)
            OutlinedTextField(ip, { ip = it }, label = { Text("IP do Batocera") }, singleLine = true, modifier = Modifier.fillMaxWidth(), colors = tfColors)
            Spacer(Modifier.height(8.dp))
            OutlinedTextField(user, { user = it }, label = { Text("Usuário SSH / SMB") }, singleLine = true, modifier = Modifier.fillMaxWidth(), colors = tfColors)
            Spacer(Modifier.height(8.dp))
            OutlinedTextField(pass, { pass = it }, label = { Text("Senha") }, singleLine = true, modifier = Modifier.fillMaxWidth(), colors = tfColors,
                visualTransformation = if (showPass) VisualTransformation.None else PasswordVisualTransformation(),
                trailingIcon = { IconButton(onClick = { showPass = !showPass }) { Icon(if (showPass) Icons.Rounded.VisibilityOff else Icons.Rounded.Visibility, null, tint = TextDim) } })
            Spacer(Modifier.height(8.dp))
            OutlinedTextField(share, { share = it }, label = { Text("Pasta SMB (padrão: share)") }, singleLine = true, modifier = Modifier.fillMaxWidth(), colors = tfColors)
            Spacer(Modifier.height(12.dp))
            Button(onClick = { onSave(BatoceraCfg(ip, user, pass, share)) }, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = NeonBlue)) {
                Icon(Icons.Rounded.Save, null); Spacer(Modifier.width(8.dp)); Text("Salvar Configurações", fontWeight = FontWeight.Bold)
            }
        }
        Text("CONTROLE DE ENERGIA", color = NeonBlue, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Button(onClick = onKillEmu, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, NeonBlue)) {
            Icon(Icons.Rounded.StopCircle, null, tint = NeonBlue); Spacer(Modifier.width(8.dp)); Text("Fechar Emulador", color = TextMain)
        }
        Button(onClick = { confirm = "reiniciar o EmulationStation" to onRestartEs }, modifier = Modifier.fillMaxWidth(),
            colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, NeonBlue)) {
            Icon(Icons.Rounded.Refresh, null, tint = NeonBlue); Spacer(Modifier.width(8.dp)); Text("Reiniciar EmulationStation", color = TextMain)
        }
        Button(onClick = { confirm = "reiniciar o PC Batocera" to onReboot }, modifier = Modifier.fillMaxWidth(),
            colors = ButtonDefaults.buttonColors(containerColor = CardDark), border = BorderStroke(1.dp, DangerRed)) {
            Icon(Icons.Rounded.RestartAlt, null, tint = DangerRed); Spacer(Modifier.width(8.dp)); Text("Reiniciar PC", color = DangerRed)
        }
        Button(onClick = { confirm = "desligar o Batocera" to onPoweroff }, modifier = Modifier.fillMaxWidth(),
            colors = ButtonDefaults.buttonColors(containerColor = DangerRed)) {
            Icon(Icons.Rounded.PowerSettingsNew, null); Spacer(Modifier.width(8.dp)); Text("Desligar Batocera", fontWeight = FontWeight.Bold)
        }
    }
}
'''

def main():
    files = {
        'gradle.properties': GRADLE_PROPERTIES,
        'settings.gradle.kts': SETTINGS_GRADLE,
        'build.gradle.kts': ROOT_BUILD_GRADLE,
        'app/build.gradle.kts': APP_BUILD_GRADLE,
        'app/src/main/AndroidManifest.xml': MANIFEST_XML,
        'app/src/main/res/drawable/ic_launcher_background.xml': ICON_BG_XML,
        'app/src/main/res/drawable/ic_launcher_foreground.xml': ICON_FG_XML,
        'app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml': ICON_ADAPTIVE_XML,
        'app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml': ICON_ADAPTIVE_XML,
        'app/src/main/java/com/batocera/companion/MainActivity.kt': MAIN_KT,
    }
    for path, content in files.items():
        write(path, content)
    print('Projeto Batocera Companion gerado com sucesso!')

if __name__ == '__main__': main()
