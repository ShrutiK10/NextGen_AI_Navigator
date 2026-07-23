package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "mock_questions")
public class MockQuestion {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String companyName;
    private String role;

    @Column(length = 500)
    private String questionText;

    private String coreKeywords; // Comma-separated keywords for evaluation (e.g. "mutex,semaphore")

    public MockQuestion() {}

    public MockQuestion(String companyName, String role, String questionText, String coreKeywords) {
        this.companyName = companyName;
        this.role = role;
        this.questionText = questionText;
        this.coreKeywords = coreKeywords;
    }

    public Long getId() { return id; }
    public String getCompanyName() { return companyName; }
    public String getRole() { return role; }
    public String getQuestionText() { return questionText; }
    public String getCoreKeywords() { return coreKeywords; }
}
