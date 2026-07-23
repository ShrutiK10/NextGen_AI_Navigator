package service;

import com.nextgen.interviewer.model.CoreSubject;
import com.nextgen.interviewer.model.SubjectTopic;
import com.nextgen.interviewer.model.CoreQuestion;
import java.io.*;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class CoreSubjectService {
    private List<CoreSubject> subjectsList = new ArrayList<>();
    private final String filePath = "core_subjects.json";

    public CoreSubjectService() {
        loadCoreSubjectsData();
    }

    private void loadCoreSubjectsData() {
        try (BufferedReader reader = new BufferedReader(new FileReader(filePath))) {
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) {
                sb.append(line.trim());
            }
            // Poore JSON ko ek single tight string mein convert karna (formatting issues remove karne ke liye)
            String json = sb.toString().replaceAll("\\s+(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)", "");

            // Main Subject Blocks break down karna
            Matcher subMatcher = Pattern.compile("\\{\"subjectName\":\"([^\"]+)\",\"topics\":\\[(.*?)\\]\\}(?=\\,\\{\"subjectName\"|\\s*\\])").matcher(json);
            while (subMatcher.find()) {
                String subName = subMatcher.group(1);
                String topicsBlob = subMatcher.group(2);

                List<SubjectTopic> topics = new ArrayList<>();
                // Topic Blocks separate karna
                Matcher topicMatcher = Pattern.compile("\\{\"topicName\":\"([^\"]+)\",\"questions\":\\[(.*?)\\]\\}").matcher(topicsBlob);

                while (topicMatcher.find()) {
                    String topicName = topicMatcher.group(1);
                    String questionsBlob = topicMatcher.group(2);

                    List<CoreQuestion> questions = new ArrayList<>();
                    // Individual Questions map karna
                    Matcher qMatcher = Pattern.compile("\\{\"id\":(\\d+),\"question\":\"([^\"]+)\",\"askedIn\":\"([^\"]+)\"\\}").matcher(questionsBlob);

                    while (qMatcher.find()) {
                        questions.add(new CoreQuestion(
                                Integer.parseInt(qMatcher.group(1)), qMatcher.group(2), qMatcher.group(3)
                        ));
                    }
                    topics.add(new SubjectTopic(topicName, questions));
                }
                subjectsList.add(new CoreSubject(subName, topics));
            }
        } catch (IOException e) {
            System.out.println("[System Error]: core_subjects.json fail ho gaya.");
        }
    }

    public void displayAllSubjects() {
        System.out.println("\n📚 --- AVAILABLE CORE CS SUBJECTS ---");
        for (CoreSubject sub : subjectsList) {
            System.out.println(" ➔ [ " + sub.getSubjectName() + " ]");
        }
    }

    public List<String> getSyllabusTopics(String subjectName) {
        System.out.println("\n📋 --- FORMAL SYLLABUS FOR: " + subjectName.toUpperCase() + " ---");
        for (CoreSubject sub : subjectsList) {
            if (sub.getSubjectName().equalsIgnoreCase(subjectName)) {
                List<String> topicNames = new ArrayList<>();
                for (SubjectTopic topic : sub.getTopics()) {
                    System.out.println(" 📄 Topic: " + topic.getTopicName());
                    topicNames.add(topic.getTopicName());
                }
                return topicNames;
            }
        }
        System.out.println("Subject not found!");
        return new ArrayList<>();
    }

    public void displayPastQuestions(String subjectName, String topicName) {
        System.out.println("\n🎯 --- PAST INTERVIEW QUESTIONS ---");
        System.out.println("Subject: " + subjectName + " | Topic: " + topicName);
        System.out.println("--------------------------------------------------");

        boolean found = false;
        for (CoreSubject sub : subjectsList) {
            if (sub.getSubjectName().equalsIgnoreCase(subjectName)) {
                for (SubjectTopic topic : sub.getTopics()) {
                    if (topic.getTopicName().equalsIgnoreCase(topicName)) {
                        int index = 1;
                        for (CoreQuestion q : topic.getQuestions()) {
                            System.out.println(index + ". Q: " + q.getQuestion());
                            System.out.println("   Tags: " + q.getAskedIn());
                            System.out.println("   ............................................");
                            index++;
                        }
                        found = true;
                    }
                }
            }
        }
        if (!found) System.out.println("No questions found for this topic selection.");
    }
}