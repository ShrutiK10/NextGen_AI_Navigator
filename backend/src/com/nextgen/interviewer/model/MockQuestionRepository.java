package com.nextgen.interviewer.model;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface MockQuestionRepository extends JpaRepository<MockQuestion, Long> {
    List<MockQuestion> findByCompanyNameIgnoreCaseAndRoleIgnoreCase(String companyName, String role);
}
