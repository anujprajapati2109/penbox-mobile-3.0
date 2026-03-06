package com.penbox.mobile;

import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.ArrayAdapter;
import androidx.appcompat.app.AppCompatActivity;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;
import com.chaquo.python.PyObject;

public class MainActivity extends AppCompatActivity {
    
    private EditText targetInput;
    private Spinner moduleSpinner;
    private Button scanButton;
    private TextView resultsText;
    private Python py;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        // Initialize Python
        if (!Python.isStarted()) {
            Python.start(new AndroidPlatform(this));
        }
        py = Python.getInstance();

        // Initialize UI components
        targetInput = findViewById(R.id.target_input);
        moduleSpinner = findViewById(R.id.module_spinner);
        scanButton = findViewById(R.id.scan_button);
        resultsText = findViewById(R.id.results_text);

        // Setup spinner
        String[] modules = {
            "Select Module",
            "Attack Surface Mapper",
            "Subdomain Scanner", 
            "Port Scanner",
            "HTTP Headers",
            "SSL Checker",
            "Tech Detector",
            "XSS Scanner",
            "Directory Brute"
        };
        
        ArrayAdapter<String> adapter = new ArrayAdapter<>(this, 
            android.R.layout.simple_spinner_item, modules);
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        moduleSpinner.setAdapter(adapter);

        // Setup scan button
        scanButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startScan();
            }
        });
    }

    private void startScan() {
        String target = targetInput.getText().toString().trim();
        String module = moduleSpinner.getSelectedItem().toString();

        if (target.isEmpty()) {
            resultsText.setText("Please enter a target domain");
            return;
        }

        if (module.equals("Select Module")) {
            resultsText.setText("Please select a scan module");
            return;
        }

        resultsText.setText("Scanning " + target + " with " + module + "...");

        // Run scan in background thread
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    PyObject penboxModule = py.getModule("penbox_scanner");
                    PyObject result = penboxModule.callAttr("run_scan", target, module);
                    
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            resultsText.setText(result.toString());
                        }
                    });
                } catch (Exception e) {
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            resultsText.setText("Error: " + e.getMessage());
                        }
                    });
                }
            }
        }).start();
    }
}