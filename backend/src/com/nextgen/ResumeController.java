package com.nextgen;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/resume")
@CrossOrigin(origins = "*")
public class ResumeController {

    @PostMapping("/analyze")
    public ResponseEntity<Map<String, Object>> analyzeResume(@RequestParam("file") MultipartFile file) {
        Map<String, Object> response = new HashMap<>();

        // Test dynamic response for Streamlit connection
        int calculatedScore = 85;
        List<String> detectedIssues = Arrays.asList(
                "Core Tech Stack: Low keyword density for System Design.",
                "Formatting: Spacing needs slight alignment for ATS scanners."
        );

        response.put("score", calculatedScore);
        response.put("issues", detectedIssues);

        return ResponseEntity.ok(response);
    }
}