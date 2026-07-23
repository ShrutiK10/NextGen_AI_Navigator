package service;

import com.nextgen.interviewer.model.DSATrackQuestion;
import java.io.*;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.List;

public class DSATrackerService {
    private List<DSATrackQuestion> questions = new ArrayList<>();
    private int userStreak = 0;
    private String lastSolvedDate = "";
    private final String filePath = "dsa_tracker.json";

    public DSATrackerService() {
        loadTrackerData();
        checkStreakValidity();
    }

    // 1. JSON Parser & Loader (Backend Database Sync)
    private void loadTrackerData() {
        try (BufferedReader reader = new BufferedReader(new FileReader(filePath))) {
            StringBuilder jsonBuilder = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) {
                jsonBuilder.append(line.trim());
            }
            String json = jsonBuilder.toString();

            // Extract User Streak
            java.util.regex.Matcher streakMatcher = java.util.regex.Pattern.compile("\"userStreak\":\\s*(\\d+)").matcher(json);
            if (streakMatcher.find()) {
                this.userStreak = Integer.parseInt(streakMatcher.group(1));
            }

            // Extract Last Solved Date
            java.util.regex.Matcher dateMatcher = java.util.regex.Pattern.compile("\"lastSolvedDate\":\\s*\"([^\"]+)\"").matcher(json);
            if (dateMatcher.find()) {
                this.lastSolvedDate = dateMatcher.group(1);
            }

            // Extract Questions Blocks
            java.util.regex.Matcher questionMatcher = java.util.regex.Pattern.compile("\\{[^\\}]+\\}").matcher(json);
            while (questionMatcher.find()) {
                String qBlock = questionMatcher.group();
                if (qBlock.contains("\"id\"")) {
                    DSATrackQuestion q = new DSATrackQuestion();
                    q.setId(Integer.parseInt(extractJsonValue(qBlock, "id")));
                    q.setTitle(extractJsonValue(qBlock, "title"));
                    q.setTopic(extractJsonValue(qBlock, "topic"));
                    q.setDifficulty(extractJsonValue(qBlock, "difficulty"));
                    q.setCompanyTags(extractJsonValue(qBlock, "companyTags"));
                    q.setIsCompleted(Boolean.parseBoolean(extractJsonValue(qBlock, "isCompleted")));
                    questions.add(q);
                }
            }
        } catch (IOException e) {
            System.out.println("[System Error]: Tracker JSON file load nahi ho payi.");
        }
    }

    private String extractJsonValue(String block, String key) {
        java.util.regex.Matcher matcher = java.util.regex.Pattern.compile("\"" + key + "\":\\s*\"?([^\",\\}]+)\"?").matcher(block);
        if (matcher.find()) {
            return matcher.group(1).trim().replace("\"", "");
        }
        return "";
    }

    // 2. CRITICAL CORE: Automated Streak Break Evaluation & Pop-up Alert
    private void checkStreakValidity() {
        if (lastSolvedDate == null || lastSolvedDate.isEmpty()) return;

        LocalDate today = LocalDate.now(); // 2026-07-17
        LocalDate lastSolved = LocalDate.parse(lastSolvedDate);

        // Dono dates ke beech ka gap calculate karna
        long daysBetween = ChronoUnit.DAYS.between(lastSolved, today);

        if (daysBetween > 1) { // 1 din se zyada ka gap = Streak Break!
            int brokenStreak = userStreak;
            this.userStreak = 0; // Streak reset to 0
            this.lastSolvedDate = today.toString();
            saveTrackerData(); // File database me immediate state sync

            // HIGH-PRIORITY FRONTEND ALERT POP-UP SIMULATION
            System.out.println("\n🚨🚨🚨 [CRITICAL ALERT POP-UP] 🚨🚨🚨");
            System.out.println("⚠️ ATTENTION KRISH! STREAK BROKEN!");
            System.out.println("Oh no! Aapki " + brokenStreak + " days ki hard-earned DSA consistency streak toot gayi h.");
            System.out.println("Kal koi bhi problem solve nahi hui thi. Aaj hi code karo aur nayi streak shuru karo! 🚀");
            System.out.println("=========================================\n");
        }
    }

    // 3. DISPLAY DSA SHEET (UI Renderer Mapping)
    public void displayDsaSheet() {
        System.out.println("====================================================================================");
        System.out.println("✨ DSA TRACKER DASHBOARD | CURRENT STREAK: " + userStreak + " Days ✨");
        System.out.println("====================================================================================");
        System.out.printf("%-5s %-12s %-45s %-12s %-20s\n", "[ ]", "TOPIC", "QUESTION TITLE", "DIFFICULTY", "COMPANY TAGS");
        System.out.println("------------------------------------------------------------------------------------");

        for (DSATrackQuestion q : questions) {
            String checkbox = q.getIsCompleted() ? "[X]" : "[ ]";
            System.out.printf("%-5s %-12s %-45s %-12s %-20s\n",
                    checkbox, q.getTopic(), q.getTitle(), q.getDifficulty(), q.getCompanyTags());
        }
        System.out.println("====================================================================================\n");
    }

    // 4. CHECKBOX TOGGLE LOGIC: Complete Question & Increment Streak
    public void toggleQuestionCompletion(int questionId) {
        for (DSATrackQuestion q : questions) {
            if (q.getId() == questionId) {
                if (!q.getIsCompleted()) {
                    q.setIsCompleted(true);
                    userStreak++; // Streak incremental boost
                    lastSolvedDate = LocalDate.now().toString(); // Reset timestamp to today
                    saveTrackerData();
                    System.out.println("✅ [Success]: Question '" + q.getTitle() + "' completed! Streak points updated to: " + userStreak + " Days.");
                } else {
                    System.out.println("ℹ️ [Info]: Question pehle se hi completed hai.");
                }
                return;
            }
        }
        System.out.println("❌ [Error]: Diya gaya Question ID nahi mila.");
    }

    // 5. Database Commit (Write Back to JSON)
    private void saveTrackerData() {
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(filePath))) {
            writer.write("{\n");
            writer.write("  \"userStreak\": " + userStreak + ",\n");
            writer.write("  \"lastSolvedDate\": \"" + lastSolvedDate + "\",\n");
            writer.write("  \"questions\": [\n");
            for (int i = 0; i < questions.size(); i++) {
                DSATrackQuestion q = questions.get(i);
                writer.write("    {\n");
                writer.write("      \"id\": " + q.getId() + ",\n");
                writer.write("      \"title\": \"" + q.getTitle() + "\",\n");
                writer.write("      \"topic\": \"" + q.getTopic() + "\",\n");
                writer.write("      \"difficulty\": \"" + q.getDifficulty() + "\",\n");
                writer.write("      \"companyTags\": \"" + q.getCompanyTags() + "\",\n");
                writer.write("      \"isCompleted\": " + q.getIsCompleted() + "\n");
                String closing = (i == questions.size() - 1) ? "    }\n" : "    },\n";
                writer.write(closing);
            }
            writer.write("  ]\n}");
        } catch (IOException e) {
            System.out.println("[System Error]: Data file save fail ho gayi.");
        }
    }
}
