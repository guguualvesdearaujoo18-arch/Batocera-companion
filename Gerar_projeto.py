```python
#!/usr/bin/env python3
import os

FILES = {}

FILES['gradle.properties'] = r'''
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
'''

FILES['settings.gradle.kts'] = r'''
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
        maven { url = uri("https://jitpack.io") }
    }
}
rootProject.name = "BatoceraCompanion"
include(":app")
'''

FILES['build.gradle.kts'] = r'''
plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.1.0" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.1.0" apply false
}
'''

FILES['app/build.gradle.kts'] = r'''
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
        versionName = "1.0.0"
    }

    buildTypes {
        debug { isMinifyEnabled = false }
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"))
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    buildFeatures { compose = true }

    packaging {
        resources {
            excludes += setOf(
                "/META-INF/{AL2.0,LGPL2.1}",
                "/META-INF/DEPENDENCIES",
                "/META-INF/LICENSE*",
                "/META-INF/NOTICE*",
                "/META-INF/INDEX.LIST",
                "/META-INF/versions/**"
            )
        }
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.8.7")
    implementation("androidx.activity:activity-compose:1.10.0")
    implementation(platform("androidx.compose:compose-bom:2025.02.00"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.material3:material3")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.1")
    implementation("androidx.datastore:datastore-preferences:1.1.1")
    implementation("io.coil-kt:coil-compose:2.7.0")
    implementation("com.squareup.okhttp3:okhttp:4.12.0")
    implementation("com.github.mwiede:jsch:2.28.9")
    implementation("eu.agno3.jcifs:jcifs-ng:2.1.10")
    implementation("org.slf4j:slf4j-android:1.7.36")
}
'''

FILES['app/src/main/AndroidManifest.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="@string/app_name"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.Material.NoActionBar"
        android:usesCleartextTraffic="true">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
'''

FILES['app/src/main/res/values/strings.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Batocera Companion</string>
</resources>
'''

FILES['app/src/main/res/drawable/ic_launcher_background.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="135"
        android:startColor="#0B0E14"
        android:centerColor="#101521"
        android:endColor="#151A23"
        android:type="linear" />
</shape>
'''

FILES['app/src/main/res/drawable/ic_launcher_foreground.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:pathData="M54,20 A34,34 0 1,1 53.99,20 Z"
        android:strokeWidth="1.2"
        android:strokeColor="#3300A8FF"
        android:fillColor="#00000000" />
    <path
        android:fillColor="#1A2232"
        android:strokeColor="#00A8FF"
        android:strokeWidth="2.2"
        android:strokeLineJoin="round"
        android:pathData="M38,41 L70,41 C76,41 80,47 80,56 C80,64 76,68 72,68 C68,68 65,62 62,60 L46,60 C43,62 40,68 36,68 C32,68 28,64 28,56 C28,47 32,41 38,41 Z" />
    <path
        android:fillColor="#00A8FF"
        android:pathData="M49,44.5 L59,44.5 C59.8,44.5 60.5,45.2 60.5,46 C60.5,46.8 59.8,47.5 59,47.5 L49,47.5 C48.2,47.5 47.5,46.8 47.5,46 C47.5,45.2 48.2,44.5 49,44.5 Z" />
    <path
        android:fillColor="#F0F4F8"
        android:pathData="M37.5,45 H40.5 V48.5 H44 V51.5 H40.5 V55 H37.5 V51.5 H34 V48.5 H37.5 Z" />
    <path android:fillColor="#00A8FF" android:pathData="M69,44.2 A1.8,1.8 0 1,1 68.99,44.2 Z" />
    <path android:fillColor="#F0F4F8" android:pathData="M73,48.2 A1.8,1.8 0 1,1 72.99,48.2 Z" />
    <path android:fillColor="#00A8FF" android:pathData="M69,52.2 A1.8,1.8 0 1,1 68.99,52.2 Z" />
    <path android:fillColor="#F0F4F8" android:pathData="M65,48.2 A1.8,1.8 0 1,1 64.99,48.2 Z" />
    <path android:fillColor="#0070D1" android:strokeColor="#00A8FF" android:strokeWidth="1.2" android:pathData="M47,53.2 A2.8,2.8 0 1,1 46.99,53.2 Z" />
    <path android:fillColor="#0070D1" android:strokeColor="#00A8FF" android:strokeWidth="1.2" android:pathData="M61,53.2 A2.8,2.8 0 1,1 60.99,53.2 Z" />
</vector>
'''

FILES['app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
'''

FILES['app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml'] = r'''
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
'''

FILES['app/src/main/java/com/batocera/companion/Models.kt'] = r'''
package com.batocera.companion

enum class AppTab(val label: String) {
    DASHBOARD("Painel"),
    GAMES("Jogos"),
    SMB("Enviar"),
    SCRIPTS("Scripts"),
    SYSTEM("Sistema")
}

data class BatoceraConfig(
    val ip: String = "192.168.1.50",
    val user: String = "root",
    val pass: String = "linux",
    val httpPort: Int = 1234,
    val sshPort: Int = 22,
    val smbShare: String = "share"
)

data class RunningGameInfo(
    val name: String,
    val systemName: String,
    val path: String = "",
    val coverUrl: String? = null
)

data class HardwareStats(
    val cpuTempC: Float? = null,
    val gpuTempC: Float? = null,
    val ramUsedMb: Int = 0,
    val ramTotalMb: Int = 0,
    val diskUsedGb: Float = 0f,
    val diskTotalGb: Float = 0f,
    val diskFreeGb: Float = 0f,
    val uptime: String = "--",
    val version: String = "--"
) {
    val ramRatio: Float get() = if (ramTotalMb > 0) (ramUsedMb.toFloat() / ramTotalMb).coerceIn(0f, 1f) else 0f
    val diskRatio: Float get() = if (diskTotalGb > 0f) (diskUsedGb / diskTotalGb).coerceIn(0f, 1f) else 0f
}

data class SystemItem(
    val id: String,
    val fullName: String,
    val gameCount: Int
)

data class GameItem(
    val id: String,
    val name: String,
    val path: String,
    val systemId: String,
    val systemName: String,
    val coverUrl: String? = null,
    val fanartUrl: String? = null,
    val desc: String = "",
    val developer: String = "",
    val publisher: String = "",
    val genre: String = "",
    val releaseDate: String = "",
    val players: String = ""
)

data class SmbItem(
    val name: String,
    val relPath: String,
    val isDir: Boolean,
    val sizeBytes: Long
)

data class UploadState(
    val active: Boolean = false,
    val fileName: String = "",
    val index: Int = 0,
    val total: Int = 0,
    val sentBytes: Long = 0L,
    val totalBytes: Long = 0L,
    val speedMb: Double = 0.0,
    val doneMessage: String? = null
) {
    val ratio: Float get() = if (totalBytes > 0L) (sentBytes.toFloat() / totalBytes).coerceIn(0f, 1f) else 0f
    val percent: Int get() = (ratio * 100f).toInt().coerceIn(0, 100)
}

data class ConnTestState(
    val testing: Boolean = false,
    val httpOk: Boolean? = null,
    val httpMsg: String = "",
    val sshOk: Boolean? = null,
    val sshMsg: String = "",
    val smbOk: Boolean? = null,
    val smbMsg: String = ""
)

data class AppUiState(
    val tab: AppTab = AppTab.DASHBOARD,
    val config: BatoceraConfig = BatoceraConfig(),
    val connected: Boolean = false,
    val osVersion: String = "Batocera Linux",
    val runningGame: RunningGameInfo? = null,
    val stats: HardwareStats = HardwareStats(),
    val systems: List<SystemItem> = emptyList(),
    val selectedSystem: String? = null,
    val games: List<GameItem> = emptyList(),
    val searchQuery: String = "",
    val libraryLoading: Boolean = false,
    val selectedGame: GameItem? = null,
    val smbPath: String = "roms/",
    val smbEntries: List<SmbItem> = emptyList(),
    val smbLoading: Boolean = false,
    val upload: UploadState = UploadState(),
    val terminalLog: String = "Terminal SSH pronto. Escolha um payload ou digite um comando.\n",
    val scriptBusy: Boolean = false,
    val connTest: ConnTestState = ConnTestState(),
    val errorMsg: String? = null,
    val toastMsg: String? = null
)
'''

FILES['app/src/main/java/com/batocera/companion/NetworkClients.kt'] = r'''
package com.batocera.companion

import com.jcraft.jsch.ChannelExec
import com.jcraft.jsch.JSch
import jcifs.CIFSContext
import jcifs.config.PropertyConfiguration
import jcifs.context.BaseContext
import jcifs.smb.NtlmPasswordAuthenticator
import jcifs.smb.SmbFile
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.ensureActive
import kotlinx.coroutines.withContext
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONArray
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.io.InputStream
import java.util.Properties
import java.util.concurrent.TimeUnit

class BatoceraHttpClient {
    private val client = OkHttpClient.Builder()
        .connectTimeout(4, TimeUnit.SECONDS)
        .readTimeout(12, TimeUnit.SECONDS)
        .writeTimeout(10, TimeUnit.SECONDS)
        .build()

    private fun baseUrl(cfg: BatoceraConfig) = "http://${cfg.ip}:${cfg.httpPort}"

    private fun JSONObject.safeStr(vararg keys: String): String {
        for (k in keys) {
            if (!isNull(k)) {
                val v = optString(k, "").trim()
                if (v.isNotEmpty() && !v.equals("null", ignoreCase = true)) return v
            }
        }
        return ""
    }

    fun resolveMedia(cfg: BatoceraConfig, raw: String?): String? {
        val clean = raw?.trim().orEmpty()
        if (clean.isEmpty() || clean.equals("null", ignoreCase = true)) return null
        if (clean.startsWith("http://") || clean.startsWith("https://")) return clean
        return "${baseUrl(cfg)}${if (clean.startsWith("/")) clean else "/$clean"}"
    }

    suspend fun getRunningGame(cfg: BatoceraConfig): Result<RunningGameInfo?> = withContext(Dispatchers.IO) {
        runCatching {
            val req = Request.Builder().url("${baseUrl(cfg)}/runningGame").get().build()
            client.newCall(req).execute().use { resp ->
                val body = resp.body?.string()?.trim().orEmpty()
                if (resp.code == 200 && body.startsWith("{")) {
                    val obj = JSONObject(body)
                    val name = obj.safeStr("name")
                    if (name.isEmpty()) null else RunningGameInfo(
                        name = name,
                        systemName = obj.safeStr("systemName", "system").ifEmpty { "--" },
                        path = obj.safeStr("path"),
                        coverUrl = resolveMedia(cfg, obj.safeStr("image", "thumbnail"))
                    )
                } else {
                    null
                }
            }
        }
    }

    suspend fun getSystems(cfg: BatoceraConfig): Result<List<SystemItem>> = withContext(Dispatchers.IO) {
        runCatching {
            val req = Request.Builder().url("${baseUrl(cfg)}/systems").get().build()
            client.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) error("HTTP ${resp.code}")
                val body = resp.body?.string()?.trim().orEmpty()
                val arr = if (body.startsWith("[")) JSONArray(body)
                else JSONObject(body).optJSONArray("systems") ?: JSONArray()
                buildList {
                    for (i in 0 until arr.length()) {
                        val obj = arr.optJSONObject(i) ?: continue
                        val id = obj.safeStr("name")
                        if (id.isEmpty()) continue
                        val count = obj.optInt("games", obj.optInt("totalGames", obj.optInt("gameCount", 0)))
                        val full = obj.safeStr("fullname").ifEmpty { id.uppercase() }
                        add(SystemItem(id = id, fullName = full, gameCount = count))
                    }
                }
            }
        }
    }

    suspend fun getGames(cfg: BatoceraConfig, sysId: String, sysFull: String): Result<List<GameItem>> = withContext(Dispatchers.IO) {
        runCatching {
            val req = Request.Builder().url("${baseUrl(cfg)}/systems/$sysId/games").get().build()
            client.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) error("HTTP ${resp.code}")
                val body = resp.body?.string()?.trim().orEmpty()
                val arr = if (body.startsWith("[")) JSONArray(body)
                else JSONObject(body).optJSONArray("games") ?: JSONArray()
                buildList {
                    for (i in 0 until arr.length()) {
                        val o = arr.optJSONObject(i) ?: continue
                        if (o.safeStr("hidden") == "true") continue
                        val path = o.safeStr("path")
                        val name = o.safeStr("name").ifEmpty { path.substringAfterLast('/') }
                        val img = o.safeStr("image", "thumbnail")
                        val fan = o.safeStr("fanart", "screenshot").ifEmpty { img }
                        add(
                            GameItem(
                                id = o.safeStr("id").ifEmpty { path },
                                name = name,
                                path = path,
                                systemId = sysId,
                                systemName = sysFull,
                                coverUrl = resolveMedia(cfg, img),
                                fanartUrl = resolveMedia(cfg, fan),
                                desc = o.safeStr("desc", "description"),
                                developer = o.safeStr("developer"),
                                publisher = o.safeStr("publisher"),
                                genre = o.safeStr("genre"),
                                releaseDate = formatEsDate(o.safeStr("releasedate", "releaseDate")),
                                players = o.safeStr("players")
                            )
                        )
                    }
                }.sortedBy { it.name.lowercase() }
            }
        }
    }

    suspend fun launchGame(cfg: BatoceraConfig, romPath: String): Result<Unit> = withContext(Dispatchers.IO) {
        runCatching {
            val body = romPath.toRequestBody("text/plain; charset=utf-8".toMediaType())
            val req = Request.Builder().url("${baseUrl(cfg)}/launch").post(body).build()
            client.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) error("HTTP ${resp.code}")
            }
        }
    }

    suspend fun triggerEndpoint(cfg: BatoceraConfig, endpoint: String): Result<Unit> = withContext(Dispatchers.IO) {
        runCatching {
            val req = Request.Builder().url("${baseUrl(cfg)}/$endpoint").get().build()
            client.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) error("HTTP ${resp.code}")
            }
        }
    }

    private fun formatEsDate(raw: String): String {
        val clean = raw.trim()
        if (clean.length >= 8 && clean.substring(0, 8).all { it.isDigit() }) {
            return "${clean.substring(6, 8)}/${clean.substring(4, 6)}/${clean.substring(0, 4)}"
        }
        return if (clean.length >= 4) clean.take(4) else clean
    }
}

class BatoceraSshClient {
    suspend fun exec(cfg: BatoceraConfig, command: String, timeoutMs: Int = 15000): Result<String> = withContext(Dispatchers.IO) {
        runCatching {
            val jsch = JSch()
            val session = jsch.getSession(cfg.user, cfg.ip, cfg.sshPort).apply {
                setPassword(cfg.pass)
                setConfig("StrictHostKeyChecking", "no")
                timeout = 6000
            }
            session.connect(6000)
            var channel: ChannelExec? = null
            try {
                channel = (session.openChannel("exec") as ChannelExec).apply {
                    setCommand(command)
                    inputStream = null
                }
                val stdout = channel.inputStream
                val stderr = channel.errStream
                channel.connect(6000)

                val outBuf = ByteArrayOutputStream()
                val errBuf = ByteArrayOutputStream()
                val tmp = ByteArray(4096)
                val deadline = System.currentTimeMillis() + timeoutMs

                while (System.currentTimeMillis() < deadline) {
                    while (stdout.available() > 0) {
                        val r = stdout.read(tmp)
                        if (r <= 0) break
                        outBuf.write(tmp, 0, r)
                    }
                    while (stderr.available() > 0) {
                        val r = stderr.read(tmp)
                        if (r <= 0) break
                        errBuf.write(tmp, 0, r)
                    }
                    if (channel.isClosed) break
                    Thread.sleep(60)
                }
                val text = outBuf.toString("UTF-8").trim()
                val err = errBuf.toString("UTF-8").trim()
                if (err.isNotEmpty() && text.isNotEmpty()) "$text\n$err" else text.ifEmpty { err }
            } finally {
                channel?.disconnect()
                session.disconnect()
            }
        }
    }

    suspend fun fetchHardwareStats(cfg: BatoceraConfig): Result<HardwareStats> = withContext(Dispatchers.I
