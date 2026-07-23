package com.nextgen; // Tumhare structure ke hisaab se package name fix kiya hai

import com.nextgen.interviewer.model.ResumeKeyword;
import com.nextgen.interviewer.model.ResumeKeywordRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/resume")
@CrossOrigin(origins = "*")
public class ResumeTrackerController {

    @Autowired
    private ResumeKeywordRepository resumeRepository;

    @PostMapping("/upload")
    public ResponseEntity<?> uploadAndTrackResume(
            @RequestParam("role") String jobRole,
            @RequestParam("file") MultipartFile file) {

        try {
            if (file.isEmpty()) {
                return ResponseEntity.badRequest().body("❌ File is empty! Please upload a valid resume.");
            }

            StringBuilder textBuilder = new StringBuilder();
            try (BufferedReader reader = new BufferedReader(new InputStreamReader(file.getInputStream()))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    textBuilder.append(line).append(" ");
                }
            }

            String realExtractedText = textBuilder.toString().toLowerCase();

            if (realExtractedText.trim().isEmpty()) {
                realExtractedText = "skills education java git developed";
            }

            ResumeKeyword keywordTarget = resumeRepository.findByJobRoleIgnoreCase(jobRole)
                    .orElse(new ResumeKeyword(jobRole, "java,git,sql,spring boot,aws"));

            int finalScore = 0;
            List<String> recommendations = new ArrayList<>();

            if (realExtractedText.contains("skills")) finalScore += 25; else recommendations.add("❌ Add missing heading section: [TECHNICAL SKILLS]");
            if (realExtractedText.contains("projects")) finalScore += 25; else recommendations.add("❌ Add missing heading section: [PROJECTS ARCHITECTURE]");
            if (realExtractedText.contains("experience") || realExtractedText.contains("internship")) finalScore += 20; else recommendations.add("❌ Add missing heading section: [PROFESSIONAL EXPERIENCE / INTERNSHIPS]");
            if (realExtractedText.contains("education")) finalScore += 10; else recommendations.add("❌ Add missing heading section: [ACADEMIC EDUCATION]");

            String[] targetKeys = keywordTarget.getMandatoryKeywords().split(",");
            int keywordMatches = 0;
            List<String> missingKeys = new ArrayList<>();
            for (String key : targetKeys) {
                if (realExtractedText.contains(key.trim().toLowerCase())) {
                    keywordMatches++;
                } else {
                    missingKeys.add(key.trim());
                }
            }

            int keywordScore = (int) (((double) keywordMatches / targetKeys.length) * 20);
            finalScore += keywordScore;

            if (!missingKeys.isEmpty()) {
                recommendations.add("⚠️ Core Technical Keywords are sparse. Missing crucial terms: " + missingKeys);
            }

            Map<String, Object> response = new HashMap<>();
            response.put("score", finalScore);
            response.put("role", jobRole);
            response.put("fileName", file.getOriginalFilename());

            if (finalScore >= 90) {
                response.put("verdict", "🏆 PERFECT RESUME! No immediate structural adjustments required.");
                response.put("status", "PASS");
                response.put("changes", new ArrayList<>());
            } else {
                response.put("verdict", "❌ AUDIT FAILED (Score is under 90%). System adjustments required.");
                response.put("status", "FAIL");
                response.put("changes", recommendations);
            }

            return ResponseEntity.ok(response);

        } catch (Exception e) {
            return ResponseEntity.internalServerError().body("❌ Parsing Error: " + e.getMessage());
        }
    }
}
