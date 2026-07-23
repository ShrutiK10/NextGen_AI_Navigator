package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "interview_questions")
public class InterviewQuestion {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String companyName;
    private String topic;      // e.g., Heaps, DP, Trees
    private String difficulty; // Easy, Medium, Hard

    @Column(length = 500)
    private String questionText;

    // Constructors
    public InterviewQuestion() {}

    public InterviewQuestion(String companyName, String topic, String difficulty, String questionText) {
        this.companyName = companyName;
        this.topic = topic;
        this.difficulty = difficulty;
        this.questionText = questionText;
    }

    // Getters and Setters
    public Long getId() { return id; }
    public String getCompanyName() { return companyName; }
    public String getTopic() { return topic; }
    public String getDifficulty() { return difficulty; }
    public String getQuestionText() { return questionText; }
}
