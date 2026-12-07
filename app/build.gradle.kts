import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    namespace = "com.muslimsalat.quest"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.muslimsalat.quest"
        minSdk = 32
        // Hybrid 2D and immersive apps must target 34 on the Meta Horizon Store.
        targetSdk = 34
        versionCode = 2
        versionName = "1.0.0"

        // For testing against a local server or fixture: -PapiBase=http://10.0.2.2:8080 -PappsUrl=...
        val apiBase = (project.findProperty("apiBase") as String?) ?: "https://muslimsalat.com"
        buildConfigField("String", "API_BASE", "\"$apiBase\"")
        buildConfigField("String", "APPS_URL", "\"${(project.findProperty("appsUrl") as String?) ?: "$apiBase/api/apps.json"}\"")
        // In-app purchase tips (SPEC section 8).
        buildConfigField("boolean", "SUPPORT_ENABLED", "true")
        buildConfigField("String", "QUEST_APP_ID", "\"${(project.findProperty("questAppId") as String?).orEmpty()}\"")
        ndk { abiFilters += "arm64-v8a" }
    }

    // "standard" is 1.0: the Qibla as bearing and distance. "seethrough" adds the immersive Qibla view,
    // which stays out of the store until it has passed on a real headset.
    flavorDimensions += "qibla"
    productFlavors {
        create("standard") {
            dimension = "qibla"
            isDefault = true
            buildConfigField("boolean", "SEE_THROUGH_QIBLA", "false")
        }
        create("seethrough") {
            dimension = "qibla"
            buildConfigField("boolean", "SEE_THROUGH_QIBLA", "true")
        }
    }

    // The user holds the signing key. It lives outside the repository, described by
    // ~/.ms-signing/quest/keystore.properties (storeFile, storePassword, keyAlias, keyPassword).
    // Without it the release build is simply unsigned.
    val keystoreProps = Properties().apply {
        val f = File(System.getProperty("user.home"), ".ms-signing/quest/keystore.properties")
        if (f.exists()) f.inputStream().use { load(it) }
    }
    signingConfigs {
        if (keystoreProps.getProperty("storeFile") != null) create("store") {
            storeFile = file(keystoreProps.getProperty("storeFile"))
            storePassword = keystoreProps.getProperty("storePassword")
            keyAlias = keystoreProps.getProperty("keyAlias")
            keyPassword = keystoreProps.getProperty("keyPassword")
        }
    }
    buildTypes {
        release {
            signingConfigs.findByName("store")?.let { signingConfig = it }
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    buildFeatures {
        compose = true
        buildConfig = true
    }
    androidResources { generateLocaleConfig = true }
    packaging { resources.excludes += "/META-INF/{AL2.0,LGPL2.1}" }
    lint {
        // The Meta Horizon Store asks for API 34; Google Play's newer floor does not apply.
        disable += "ExpiredTargetSdkVersion"
    }
}

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2025.09.00")
    implementation(composeBom)
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.core:core-ktx:1.17.0")
    implementation("androidx.activity:activity-compose:1.11.0")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.9.4")
    implementation("androidx.work:work-runtime-ktx:2.10.5")
    implementation("androidx.media3:media3-exoplayer:1.8.0")
    implementation("androidx.media3:media3-session:1.8.0")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.2")
    implementation("com.meta.horizon.platform.sdk:core-kotlin:0.2.2")
    implementation("com.meta.horizon.platform.sdk:iap-kotlin:0.2.2")

    testImplementation("junit:junit:4.13.2")
    testImplementation("org.json:json:20240303")
}
