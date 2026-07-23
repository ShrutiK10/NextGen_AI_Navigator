package com.nextgen.interviewer.model;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface ResumeKeywordRepository extends JpaRepository<ResumeKeyword, Long> {
    Optional<ResumeKeyword> findByJobRoleIgnoreCase(String jobRole);
}
