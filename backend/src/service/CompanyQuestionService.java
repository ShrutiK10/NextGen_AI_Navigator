package service;

import com.nextgen.interviewer.model.CompanyQuestion;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

public class CompanyQuestionService {
    private List<CompanyQuestion> questionBank = new ArrayList<>();

    public CompanyQuestionService() {
        loadDataFromFile();
    }

    private void loadDataFromFile() {
        String filePath = "interview_data.txt"; // Agar bahar rakhi hai toh "interview_data.txt" kar lena
        long idCounter = 1;

        try (BufferedReader br = new BufferedReader(new FileReader(filePath))) {
            String line;
            while ((line = br.readLine()) != null) {
                if (line.trim().isEmpty()) continue;

                String[] data = line.split("\\|");
                if (data.length == 5) { // Ab 5 fields hain data mein
                    CompanyQuestion q = new CompanyQuestion();
                    q.setId(idCounter++);
                    q.setCompanyName(data[0].trim());
                    q.setQuestionTitle(data[1].trim());
                    q.setDifficulty(data[2].trim());
                    q.setTopic(data[3].trim()); // New
                    q.setInterviewPattern(data[4].trim());

                    questionBank.add(q);
                }
            }
            System.out.println("[System Info]: Loaded " + questionBank.size() + " questions with advanced filter metrics.");
        } catch (IOException e) {
            System.out.println("[System Error]: Data file load fail ho gayi.");
            e.printStackTrace();
        }
    }

    // UPDATED ADVANCED FILTER FUNCTION
    public void filterQuestionsAdvanced(String company, String difficulty, String topic) {
        System.out.println("\n=== ADVANCED FILTER RESULT ===");
        System.out.println("Filters Applied ➔ Company: " + company + " | Difficulty: " + difficulty + " | Topic: " + topic);
        System.out.println("=================================");

        boolean found = false;
        int count = 1;

        for (CompanyQuestion q : questionBank) {
            // Teeno conditions ek sath match honi chahiye
            if (q.getCompanyName().equalsIgnoreCase(company) &&
                    q.getDifficulty().equalsIgnoreCase(difficulty) &&
                    q.getTopic().equalsIgnoreCase(topic)) {

                System.out.println(count + ". " + q.getQuestionTitle());
                System.out.println("   Round/Pattern: " + q.getInterviewPattern());
                System.out.println("---------------------------------");
                found = true;
                count++;
            }
        }

        if (!found) {
            System.out.println("Koi question nahi mila jo in teeno filters ko match kare.");
        }
    }
}